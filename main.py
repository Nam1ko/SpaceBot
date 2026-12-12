import logging

from telegram.ext import Application, CommandHandler

from config import TELEGRAM_BOT_TOKEN
from presentation.handlers import start, help_command

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

def main():
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    print("Бот запущен")

    application.run_polling()


if __name__ == "__main__":
    main()