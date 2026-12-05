import os, requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN") or os.environ.get("BOT_TOKEN")
TD_KEY = os.environ.get("TWELVEDATA_API_KEY")

# --- PREMIUM SYSTEM - Works for Bot-Hosting & Fadehost ---
os.makedirs("data", exist_ok=True)
PREMIUM_FILE = "data/premium.txt"
MY_ID = 8776122415
if not os.path.exists(PREMIUM_FILE):
    open(PREMIUM_FILE, "w").write(str(MY_ID))

def get_premium_users():
    try:
        with open(PREMIUM_FILE) as f:
            return set(int(x.strip()) for x in f if x.strip())
    except:
        return {MY_ID}

def is_premium(user_id):
    return user_id in get_premium_users()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Halal Signals Bot is online ✅\n\n"
        "Send /signal for live XAUUSD signal\n"
        "Send /gold for Gold price only"
    )

def get_rsi(closes, period=14):
    gains, losses = [], []
    for i in range(1, len(closes)):
        diff = closes[i] - closes[i-1]
        gains.append(max(diff, 0))
        losses.append(max(-diff, 0))
    if len(gains) < period:
        return 50
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    if avg_loss == 0:
        return 100
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def get_signal(symbol="XAU/USD"):
    url = "https://api.twelvedata.com/time_series"
    params = {"symbol": symbol, "interval": "1h", "outputsize": 50, "apikey": TD_KEY}
    r = requests.get(url, params=params, timeout=15).json()
    if "values" not in r:
        return None, f"API error: {r.get('message', 'No data')}"
    closes = [float(x["close"]) for x in reversed(r["values"])]
    price = closes[-1]
    ma = sum(closes[-20:]) / 20
    rsi = get_rsi(closes)

    if rsi < 35 and price > ma:
        sig, emoji = "BUY", "🟢"
        tp, sl = price * 1.004, price * 0.998
    elif rsi > 65 and price < ma:
        sig, emoji = "SELL", "🔴"
        tp, sl = price * 0.996, price * 1.002
    else:
        sig, emoji = "WAIT / NO TRADE", "🟡"
        tp, sl = price * 1.002, price * 0.998

    text = (
        f"{emoji} HALAL SIGNAL — {symbol}\n\n"
        f"Signal: {sig}\n"
        f"Price: {price:.2f}\n"
        f"TP: {tp:.2f}\n"
        f"SL: {sl:.2f}\n"
        f"RSI (1H): {rsi:.1f}\n"
        f"MA (20): {ma:.2f}\n\n"
        f"⚠️ Indicator signal only. No be financial advice. Manage risk."
    )
    return price, text

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_premium(user_id):
        await update.message.reply_text("🔒 This signal na for Premium users only.\nContact admin to subscribe.")
        return
    if not TD_KEY:
        await update.message.reply_text("No TWELVEDATA_API_KEY for FadeHost yet. Add am for Environment.")
        return
    await update.message.reply_text("Fetching live XAUUSD... ⏳")
    _, text = get_signal("XAU/USD")
    await update.message.reply_text(text)

async def gold(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_premium(user_id):
        await update.message.reply_text("🔒 This signal na for Premium users only.\nContact admin to subscribe.")
        return
    _, text = get_signal("XAU/USD")
    await update.message.reply_text(text)

def main():
    if not TOKEN:
        print("ERROR: No TELEGRAM_BOT_TOKEN")
        return
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("signal", signal))
    app.add_handler(CommandHandler("gold", gold))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
