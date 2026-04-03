from bot.client import get_client

print("🚀 Script started")

try:
    client = get_client()
    print("📡 Fetching balance...")

    balance = client.futures_account_balance()

    print("✅ Connected successfully!")
    print(balance)

except Exception as e:
    print("❌ Error:", e)