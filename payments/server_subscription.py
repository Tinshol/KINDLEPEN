# payments/server_subscription.py

import os, hmac, hashlib, base64, json, sqlite3, time
from contextlib import contextmanager
from flask import Flask, request, render_template, jsonify, abort
import requests

# -------- Project integration --------
try:
    from user_manager import user_manager
except Exception:
    user_manager = None

app = Flask(
    __name__,
    template_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), "templates"),
)

# -------- Env --------
FLW_PUBLIC_KEY   = os.getenv("FLW_PUBLIC_KEY", "FLWPUBK_TEST-xxxx")
FLW_SECRET_KEY   = os.getenv("FLW_SECRET_KEY", "FLWSECK_TEST-xxxx")
FLW_SECRET_HASH  = os.getenv("FLW_SECRET_HASH", "")
BASE_URL         = os.getenv("BASE_URL", "http://localhost:5005")
WEBHOOK_URL      = os.getenv("WEBHOOK_URL", "")  # optional

# NGN-only plans
SUBSCRIPTION_PLANS = {
    "basic": {"tokens": int(os.getenv("TOKENS_BASIC", "1000")), "prices": {"NGN": 15000}},
    "pro":   {"tokens": int(os.getenv("TOKENS_PRO", "2500")),   "prices": {"NGN": 30000}},
}

# -------- Idempotency (SQLite) --------
DB_PATH = os.path.join(os.path.dirname(__file__), "payments_idem.sqlite3")

def _init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            """
            CREATE TABLE IF NOT EXISTS processed_payments (
                tx_ref TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                plan TEXT NOT NULL,
                transaction_id TEXT NOT NULL,
                credited_at INTEGER NOT NULL
            )
            """
        )
        con.commit()

@contextmanager
def db_conn():
    con = sqlite3.connect(DB_PATH, timeout=10, isolation_level="EXCLUSIVE")
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()

def mark_processed(tx_ref: str, user_id: int, plan: str, transaction_id: str) -> bool:
    try:
        with db_conn() as con:
            con.execute(
                "INSERT INTO processed_payments (tx_ref, user_id, plan, transaction_id, credited_at) VALUES (?,?,?,?,?)",
                (tx_ref, int(user_id), plan, str(transaction_id), int(time.time())),
            )
        return True
    except sqlite3.IntegrityError:
        return False

# -------- Helpers --------
def verify_transaction(transaction_id: str):
    url = f"https://api.flutterwave.com/v3/transactions/{transaction_id}/verify"
    headers = {"Authorization": f"Bearer {FLW_SECRET_KEY}"}
    r = requests.get(url, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()

def _plan_price_ok(plan_key: str, amount, currency: str) -> bool:
    plan = SUBSCRIPTION_PLANS.get(plan_key)
    if not plan:
        return False
    price_map = plan["prices"]
    cur = str(currency).upper()
    try:
        amt_i = int(float(amount))
    except Exception:
        return False
    return cur in price_map and amt_i == int(price_map[cur])

def parse_tx_ref(tx_ref: str):
    # Expecting SUB-<user_id>-<plan>-<timestamp>
    try:
        _, user_id, plan, _ = tx_ref.split("-", 3)
        return int(user_id), plan
    except Exception:
        return None, None

def notify_internal_webhook(payload: dict):
    if not WEBHOOK_URL:
        return
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=10)
    except Exception:
        pass

def secure_compare(a: str, b: str) -> bool:
    return hmac.compare_digest((a or ""), (b or ""))

# -------- Routes --------
@app.get("/subscribe")
def subscribe_page():
    return render_template(
        "payment.html",
        FLW_PUBLIC_KEY=FLW_PUBLIC_KEY,
        BASE_URL=BASE_URL,
        PLANS_JSON=json.dumps(SUBSCRIPTION_PLANS),
    )

@app.post("/flw/webhook")
def flw_webhook():
    # 1) Verify signature
    raw = request.data or b""
    verif_hash = request.headers.get("verif-hash")
    flw_sig    = request.headers.get("flutterwave-signature")

    ok = False
    if FLW_SECRET_HASH:
        if verif_hash and secure_compare(verif_hash, FLW_SECRET_HASH):
            ok = True
        elif flw_sig:
            mac = hmac.new(FLW_SECRET_HASH.encode("utf-8"), raw, hashlib.sha256).digest()
            expected = base64.b64encode(mac).decode("utf-8")
            if secure_compare(flw_sig, expected):
                ok = True
    if not ok:
        return abort(403)

    payload = request.get_json(force=True, silent=True) or {}
    data = payload.get("data") or {}
    transaction_id = data.get("id")
    tx_ref = data.get("tx_ref")

    # 2) Verify with Flutterwave API
    try:
        verify = verify_transaction(str(transaction_id))
    except Exception as e:
        return f"Verification error: {e}", 502

    v_status = (verify.get("status") or "").lower()
    v_data   = verify.get("data") or {}
    if v_status != "success":
        return "Not successful yet", 202

    v_txref  = v_data.get("tx_ref") or tx_ref
    amount   = v_data.get("amount")
    currency = v_data.get("currency")

    user_id, plan = parse_tx_ref(v_txref or "")
    if not user_id or plan not in SUBSCRIPTION_PLANS:
        return "Invalid tx_ref", 400
    if not _plan_price_ok(plan, amount, currency):
        return "Amount/currency mismatch", 400

    # 3) Idempotency first
    if not mark_processed(v_txref, user_id, plan, str(transaction_id)):
        return jsonify({"ok": True, "note": "already processed"})

    # 4) Credit tokens
    tokens = SUBSCRIPTION_PLANS[plan]["tokens"]
    if user_manager is not None:
        try:
            user_manager.update_tokens(user_id, tokens)
        except Exception:
            pass

    # 5) Notify internal webhook (optional)
    notify_internal_webhook({
        "event": "subscription.paid",
        "user_id": user_id,
        "plan": plan,
        "tokens_added": tokens,
        "tx_ref": v_txref,
        "transaction_id": transaction_id,
        "source": "flw_webhook"
    })

    return jsonify({"ok": True})

@app.get("/payment/verify")
def payment_verify_redirect():
    tx_ref = request.args.get("tx_ref")
    transaction_id = request.args.get("transaction_id")
    if not tx_ref or not transaction_id:
        return "Missing tx_ref or transaction_id", 400

    # 1) Verify with Flutterwave API
    try:
        data = verify_transaction(str(transaction_id))
    except Exception as e:
        return f"Verification error: {e}", 502

    flw_status = (data.get("status") or "").lower()
    d          = data.get("data") or {}
    amount     = d.get("amount")
    currency   = d.get("currency")
    tx_ref_v   = d.get("tx_ref")

    if flw_status != "success":
        return "Payment not successful yet.", 400
    if tx_ref_v and tx_ref_v != tx_ref:
        return "tx_ref mismatch.", 400

    user_id, plan = parse_tx_ref(tx_ref_v or tx_ref)
    if not user_id or plan not in SUBSCRIPTION_PLANS:
        return "Invalid tx_ref content.", 400
    if not _plan_price_ok(plan, amount, currency):
        return "Amount/currency mismatch.", 400

    # 2) Idempotency first
    if not mark_processed(tx_ref_v or tx_ref, user_id, plan, str(transaction_id)):
        return f"✅ Payment already verified earlier. Tokens are applied to user {user_id}. You can close this page."

    # 3) Credit tokens
    tokens = SUBSCRIPTION_PLANS[plan]["tokens"]
    if user_manager is not None:
        try:
            user_manager.update_tokens(user_id, tokens)
        except Exception:
            pass

    # 4) Notify internal webhook
    notify_internal_webhook({
        "event": "subscription.paid",
        "user_id": user_id,
        "plan": plan,
        "tokens_added": tokens,
        "tx_ref": tx_ref_v or tx_ref,
        "transaction_id": transaction_id,
        "source": "redirect_verify"
    })

    return f"✅ Payment verified. {tokens} tokens added to user {user_id}. You can close this page."

if __name__ == "__main__":
    _init_db()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5005")))
