import os, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("8592404859:AAEQlzydSQyUk1_VEi_mWL6Bp9YJt2aSeFg")

def keep_alive():
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
        def log_message(self, *a): pass
    HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), H).serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Prospa Signals Bot 📈\n\nCommands:\n/signal - Get today's signal\n/help - How to use")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Tap /signal for latest signal. Trade with care. Not financial advice.")

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📊 PROSPA SIGNAL - TODAY\n\nPair: EUR/USD\nDirection: BUY\nEntry: 1.0850\nTP1: 1.0880\nTP2: 1.0910\nSL: 1.0820\n\n⚠️ Education only.")

def main():
    threading.Thread(target=keep_alive, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("signal", signal))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
