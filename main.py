
import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

movies = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! RAISBUVA KINO botiga xush kelibsiz!\n\n"
        "Kino kodini yuboring. Masalan: 1001"
    )

async def save_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.channel_post
    if not message or not message.caption:
        return

    code = message.caption.strip()
    if code.isdigit() and message.video:
        movies[code] = message.video.file_id

async def find_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text.strip()

    if code in movies:
        await context.bot.send_video(
            chat_id=update.effective_chat.id,
            video=movies[code],
            caption="RAISBUVA KINO"
        )
    else:
        await update.message.reply_text(
            "Bu koddagi kino topilmadi. Boshqa kodni tekshiring."
        )

def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN sozlanmagan")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.ChatType.CHANNEL, save_movie)
    )
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, find_movie)
    )

    app.run_polling()

if __name__ == "__main__":
    main()
