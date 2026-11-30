from telegram.ext import Application

app = Application.builder().token(TOKEN).build()
app.add_handler(...)
app.run_polling()
