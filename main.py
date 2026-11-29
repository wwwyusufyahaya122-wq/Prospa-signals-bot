import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("8592404859:AAEQlzydSQyUk1_VEi_mWL6Bp9YJt2aSeFg")
ADMIN = "your_username_here"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Prospa Signals Bot 📈\n\n"
        "Commands:\n"
        "/signal - Get today's signal\n"
        "/help - How to use this bot\n\n"
        "⚠️ Not financial advice. Trade with care."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "How to use:\n"
        "1. Tap /signal for latest signal\n"
        "2. Join our channel for updates\n"
        "3. Never risk money you can't afford to lose"
    )

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📊 PROSPA SIGNAL - TODAY\n\n"
        "Pair: EUR/USD\n"
        "Direction: BUY\n"
        "Entry: 1.0850\n"
        "TP1: 1.0880\n"
        "TP2: 1.0910\n"
        "SL: 1.0820\n\n"
        "⚠️ This is for education only."
    )
    await update.message.reply_text(text)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("signal", signal))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
