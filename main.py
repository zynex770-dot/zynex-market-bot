import os
from telegram import Update
from telegram.ext import (
ApplicationBuilder,
CommandHandler,
ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"🚀 ZYNEX MARKET га хуш келибсиз!\n\n"
"🛍 Бизнинг маркетплейсимиз тез орада ишга тушади!"
)

def main():
if not TOKEN:
raise ValueError("BOT_TOKEN sozlanmagan!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("ZYNEX MARKET BOT ishga tushdi!")
app.run_polling()
if name == "main":
main()
