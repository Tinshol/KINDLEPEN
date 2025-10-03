# user_manager.py
import os
import mysql.connector

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "password")
DB_NAME = os.getenv("DB_NAME", "telegram_bot_db")

def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME
    )

def create_user(telegram_id: int, username: str):
    """
    Insert user if not exists, or update username if already exists.
    Default: 0 tokens, 'inactive' subscription.
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        INSERT INTO users (telegram_id, username, token_balance, subscription_status)
        VALUES (%s, %s, 0, 'inactive')
        ON DUPLICATE KEY UPDATE username = VALUES(username)
        """,
        (telegram_id, username),
    )
    conn.commit()
    cursor.close()
    conn.close()

def get_user(telegram_id: int):
    """Fetch user record by Telegram ID."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE telegram_id = %s", (telegram_id,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def update_tokens(telegram_id: int, amount: int):
    """Add or deduct tokens from user balance."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE users
        SET token_balance = token_balance + %s
        WHERE telegram_id = %s
        """,
        (amount, telegram_id),
    )
    conn.commit()
    cursor.close()
    conn.close()

def has_sufficient_tokens(telegram_id: int, cost: int = 100) -> bool:
    """Check if user has enough tokens for an action (default: 100)."""
    user = get_user(telegram_id)
    if not user:
        return False
    return user["token_balance"] >= cost
