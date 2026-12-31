
import os
import logging
from flask import Flask
from threading import Thread
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

app_web = Flask(__name__)

@app_web.route("/")
def home():
    return "RAISBUVA KINO BOT ISHLAYAPTI!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! RAISBUVA KINO botiga xush kelibsiz!\n\n"
        "Kino kodini yuboring. Masalan: 1001"
    )

async def save_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.channel_post
    if not msg or not msg.caption:
        return

    code = msg.caption.strip()
    if code.isdigit() and (msg.video or msg.document):
        context.application.bot_data.setdefault("movies", {})[code] = msg.message_id

async def find_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text.strip()
    movies = context.application.bot_data.get("movies", {})

    if code in movies:
        await context.bot.copy_message(
            chat_id=update.effective_chat.id,
            from_chat_id=os.getenv("CHANNEL_ID"),
            message_id=movies[code]
        )
    else:
        await update.message.reply_text("Bu kod bo‘yicha kino topilmadi.")

async def run_bot():
    token = os.getenv("BOT_TOKEN")
    application = Application.builder().token(token).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        MessageHandler(filters.ChatType.CHANNEL, save_movie)
    )
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, find_movie)
    )

    await application.initialize()
    await application.start()
    await application.updater.start_polling()
    import asyncio
    await asyncio.Event().wait()

def start_services():
    import asyncio
    asyncio.run(run_bot())

if __name__ == "__main__":
    Thread(target=start_services, daemon=True).start()
    app_web.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
