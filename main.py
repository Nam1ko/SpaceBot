import logging
from html import unescape
from bs4 import BeautifulSoup

from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler

from config import TELEGRAM_BOT_TOKEN
from presentation.handlers import start, help_command, daily_image, mars, planet, easter_egg, settings, settings_callback

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

def clean_html_description(description):
    soup = BeautifulSoup(description, "html.parser")

    for link in soup.find_all("a"):
        link.replace_with(link.get_text())

    for tag in soup.find_all(["br"]):
        tag.replace_with("\n")

    for tag in soup.find_all(["p", "div"]):
        tag.insert_before("\n")
        tag.insert_after("\n")

    return unescape(soup.get_text()).strip()

def main():
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("dailyimage", daily_image))
    application.add_handler(CommandHandler("mars", mars))
    application.add_handler(CommandHandler("planet", planet))
    application.add_handler(CommandHandler("settings", settings))
    application.add_handler(CallbackQueryHandler(settings_callback))

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, easter_egg)
    )

    print("Бот запущен")

    application.run_polling()


if __name__ == "__main__":
    main()