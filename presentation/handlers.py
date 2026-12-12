import asyncio
import random
from datetime import datetime
from html import unescape

from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ContextTypes

from infrastructure.nasa_api import get_apod, get_mars_photo

def clean_html_description(description):
    soup = BeautifulSoup(description, "html.parser")

    for link in soup.find_all("a"):
        link.replace_with(link.get_text())

    for tag in soup.find_all("br"):
        tag.replace_with("\n")

    for tag in soup.find_all(["p", "div"]):
        tag.insert_before("\n")
        tag.insert_after("\n")

    return unescape(soup.get_text()).strip()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Я есть SpaceBot\n\n"
        "Используй /help, чтобы посмотреть команды."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Доступные команды:\n\n"
        "/start — запуск бота\n"
        "/help — список команд\n"
        "/dailyimage — фотография дня NASA\n"
        "/mars — фотографии Марса\n"
    )


async def daily_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    date = None

    if context.args:
        date = context.args[0]

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            await update.message.reply_text(
                "Неверный формат даты. Правильный формат: ГГГГ-ММ-ДД.\n"
                "Например: /dailyimage 2026-01-01"
            )
            return

    await update.message.reply_text("Получаю фотографию от NASA...")

    try:
        data = await asyncio.to_thread(get_apod, date)

        title = data.get("title", "Фотография NASA")
        explanation = clean_html_description(
            data.get("explanation", "Описание отсутствует.")
        )

        image_url = (
            data.get("hdurl")
            or data.get("url")
            or data.get("image")
        )

        media_type = data.get("media_type", "image")

        if image_url and media_type == "image":
            await update.message.reply_photo(
                photo=image_url,
                caption=title
            )

            for part in [
                explanation[i:i + 4000]
                for i in range(0, len(explanation), 4000)
            ]:
                await update.message.reply_text(part)

        elif image_url:
            await update.message.reply_text(
                f"{title}\n\nВидео:\n{image_url}\n\n"
                f"{explanation}"
            )

        else:
            await update.message.reply_text(
                f"{title}\n\n{explanation}"
            )

    except Exception as error:
        await update.message.reply_text(str(error))


async def mars(update: Update, context: ContextTypes.DEFAULT_TYPE):
    rovers = [
        "curiosity",
        "perseverance",
        "opportunity",
        "spirit"
    ]

    rover = random.choice(rovers)

    if context.args:
        rover = context.args[0].lower()

    await update.message.reply_text("Ищу фотографию Марса...")

    try:
        data = await asyncio.to_thread(get_mars_photo, rover)

        title = data["title"]
        description = clean_html_description(data["description"])
        date = data["date"]
        image_url = data["image_url"]

        caption = f"{title}\n\nМарсоход: {rover.capitalize()}\nДата: {date[:10]}"

        await update.message.reply_photo(
            photo=image_url,
            caption=caption
        )

        if description:
            for part in [
                description[i:i + 4000]
                for i in range(0, len(description), 4000)
            ]:
                await update.message.reply_text(part)

    except Exception as error:
        await update.message.reply_text(str(error))