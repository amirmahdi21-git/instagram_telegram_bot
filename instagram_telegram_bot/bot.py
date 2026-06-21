from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import BOT_TOKEN, DOWNLOAD_PATH
from downloader import download_instagram
import os

# sart / command_handler


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "\n hello"
        "put the link of the post or reel here to download it "
    )
# handler daryaft link


async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    if "instagram.com" not in url:
        await update.message.reply_text("ye link motabar estefade kon lotfan")
        return

    await update.message.reply_text("im downloading it")

    file_path = download_instagram(url, DOWNLOAD_PATH)

    if file_path and os.path.exists(file_path):
        await update.message.reply_text("it has downloaded and im sending it ")

        with open(file_path, "rb") as f:
            await update.message.reply_video(f)

        os.remove(file_path)   # delete the file
    else:
        await update.message.reply_text(
            "download faild ,check the link"
        )


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, handle_link))

    print("bot has started....")
    app.run_polling()


if __name__ == "__main__":
    main()
