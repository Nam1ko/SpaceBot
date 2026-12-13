import logging
from html import unescape
from bs4 import BeautifulSoup

from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler
from telegram import BotCommand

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

async def post_init(application):
    russian_commands = [
        BotCommand("start", "Запустить бота"),
        BotCommand("help", "Список команд"),
        BotCommand("dailyimage", "Фотография дня NASA"),
        BotCommand("mars", "Фотографии Марса"),
        BotCommand("planet", "Информация о планетах"),
        BotCommand("settings", "Настройки")
    ]

    english_commands = [
        BotCommand("start", "Start the bot"),
        BotCommand("help", "List of commands"),
        BotCommand("dailyimage", "NASA picture of the day"),
        BotCommand("mars", "Mars photos"),
        BotCommand("planet", "Planet information"),
        BotCommand("settings", "Settings")
    ]

    await application.bot.set_my_commands(russian_commands)
    await application.bot.set_my_commands(
        english_commands,
        language_code="en"
    )

def main():
    application = (
        Application.builder()
        .token(TELEGRAM_BOT_TOKEN)
        .post_init(post_init)
        .build()
    )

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

    application.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()