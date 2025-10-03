# Payments Service (Flutterwave NGN-only) — Ready to use

## Files added
- payments/server_subscription.py — Flask app with NGN-only plans, verification, and idempotency (SQLite).
- templates/payment.html — checkout page.
- payments/requirements-payments.txt — minimal dependencies.

## .env (set before running)
FLW_PUBLIC_KEY=FLWPUBK_LIVE_xxx
FLW_SECRET_KEY=FLWSECK_LIVE_xxx
FLW_SECRET_HASH=your-webhook-secret
BASE_URL=https://your-domain.com
PORT=5005
TOKENS_BASIC=1000
TOKENS_PRO=2500
# Optional: notify your internal webhook
WEBHOOK_URL=https://your-domain.com/internal/webhook

## Run the payments service
pip install -r payments/requirements-payments.txt
python payments/server_subscription.py
# open: {BASE_URL}/subscribe?user_id=<telegram_user_id>

## Telegram bot hook
In telegram_bot.py, make sure you have:
def subscribe(self, update, context):
    import os
    user_id = update.message.from_user.id
    link = f"{os.getenv('BASE_URL', 'http://localhost:5005')}/subscribe?user_id={user_id}"
    update.message.reply_text(
        "💰 Subscribe to get more tokens (NGN only):\n\n"
        "• Basic — ₦15,000 → 1,000 tokens\n"
        "• Pro — ₦30,000 → 2,500 tokens\n\n"
        f"Pay securely here: {link}\n\n"
        "After payment, your tokens will be added automatically."
    )

## Notes
- NGN only. Methods: card, bank transfer, USSD, account, NQR (subject to your Flutterwave account settings).
- We verify each payment with the Flutterwave Verify API before crediting tokens.
- Idempotency ensures the same tx_ref is not credited twice.
