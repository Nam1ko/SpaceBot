import asyncio
import random
from datetime import datetime
from html import unescape
from pathlib import Path

from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ContextTypes

from infrastructure.nasa_api import get_apod, get_mars_photo
from domain.planet_service import get_planet, get_planet_list
from application.bot_service import BotService
from presentation.keyboards import (
    get_settings_keyboard,
    get_language_keyboard,
    get_rover_keyboard
)
from domain.translations import TRANSLATIONS

bot_service = BotService()

def get_text(user_id, key):
    settings = bot_service.get_user_settings(user_id)
    language = settings.language

    translations = TRANSLATIONS.get(language, TRANSLATIONS["ru"])

    return translations[key]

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
    user_id = update.effective_user.id

    await update.message.reply_text(
        get_text(user_id, "start")
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    await update.message.reply_text(
        get_text(user_id, "help")
    )


async def daily_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    date = None

    if context.args:
        date = context.args[0]

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            await update.message.reply_text(
                get_text(update.effective_user.id, "date_error")
            )
            return

    await update.message.reply_text(
        get_text(update.effective_user.id, "daily_loading")
    )

    try:
        data = await asyncio.to_thread(get_apod, date)

        title = data.get("title") or get_text(
            update.effective_user.id,
            "nasa_title"
        )
        explanation = clean_html_description(
            data.get("explanation") or get_text(
                update.effective_user.id,
                "description_missing"
            )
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
    user_id = update.effective_user.id
    user_settings = bot_service.get_user_settings(user_id)

    rover = user_settings.preferred_rover

    if context.args:
        rover = context.args[0].lower()

    await update.message.reply_text(
        get_text(user_id, "mars_loading")
    )

    try:
        data = await asyncio.to_thread(get_mars_photo, rover)

        title = data["title"]
        description = clean_html_description(data["description"])
        date = data["date"]
        image_url = data["image_url"]

        caption = (
            f"{title}\n\n"
            f"{get_text(user_id, 'rover_label')}: {rover.capitalize()}\n"
            f"Date: {date[:10]}" if user_settings.language == "en"
            else f"{title}\n\n"
                 f"{get_text(user_id, 'rover_label')}: {rover.capitalize()}\n"
                 f"Дата: {date[:10]}"
        )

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


async def planet(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    settings = bot_service.get_user_settings(user_id)
    language = settings.language

    translations = TRANSLATIONS.get(language, TRANSLATIONS["ru"])

    if not context.args:
        planets = get_planet_list(language)

        await update.message.reply_text(
            f"{translations['planet_list']}\n\n"
            + "\n".join(planets)
            + f"\n\n{translations['planet_hint']}"
        )
        return

    data = get_planet(context.args[0])

    if not data:
        await update.message.reply_text(
            translations["planet_not_found"]
        )
        return

    key = data["key"]
    units = translations["planet_units"]

    def format_values(values):
        result = []

        for value, unit in values:
            number = value
            if language == "ru":
                number = number.replace(".", ",")
            if unit == "km":
                number = f"{int(value):,}"
                number = number.replace(",", " " if language == "ru" else ",")
            result.append(f"{number} {units[unit]}")
        return " ".join(result)

    message = (
        f"{translations['planet_names'][key]}\n\n"
        f"{translations['planet_descriptions'][key]}\n\n"
        f"{translations['distance']}: {format_values(data['distance'])}\n"
        f"{translations['radius']}: {format_values(data['radius'])}\n"
        f"{translations['day']}: {format_values(data['day'])}\n"
        f"{translations['year']}: {format_values(data['year'])}\n"
        f"{translations['moons']}: {data['moons']}"
    )

    await update.message.reply_text(message)


async def settings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_settings = bot_service.get_user_settings(user_id)

    await update.message.reply_text(
        f"{get_text(user_id, 'settings_title')}\n\n"
        f"{get_text(user_id, 'language')}: {user_settings.language}\n"
        f"{get_text(user_id, 'rover')}: {user_settings.preferred_rover.capitalize()}",
        reply_markup=get_settings_keyboard(user_settings.language)
    )

async def settings_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    data = query.data

    if data == "settings_language":
        await query.edit_message_text(
            get_text(user_id, "choose_language"),
            reply_markup=get_language_keyboard(bot_service.get_user_settings(user_id).language)
        )

    elif data == "settings_rover":
        await query.edit_message_text(
            get_text(user_id, "choose_rover"),
            reply_markup=get_rover_keyboard(bot_service.get_user_settings(user_id).language)
        )

    elif data.startswith("language_"):
        language = data.replace("language_", "")
        bot_service.update_language(user_id, language)

        await query.edit_message_text(
            f"{get_text(user_id, 'language_changed')}",
            reply_markup=get_settings_keyboard(bot_service.get_user_settings(user_id).language)
        )

    elif data.startswith("rover_"):
        rover = data.replace("rover_", "")
        bot_service.update_rover(user_id, rover)

        await query.edit_message_text(
            f"{get_text(user_id, 'rover_changed')}\n{rover.capitalize()}",
            reply_markup=get_settings_keyboard(bot_service.get_user_settings(user_id).language)
        )

    elif data == "settings_rover":

        await query.edit_message_text(
            get_text(user_id, "choose_rover"),
            reply_markup=get_rover_keyboard(bot_service.get_user_settings(user_id).language)
        )

    elif data == "settings_back":
        user_settings = bot_service.get_user_settings(user_id)

        await query.edit_message_text(
            f"{get_text(user_id, 'settings_title')}\n\n"
            f"{get_text(user_id, 'language')}: {user_settings.language}\n"
            f"{get_text(user_id, 'rover')}: {user_settings.preferred_rover.capitalize()}",
            reply_markup=get_settings_keyboard(bot_service.get_user_settings(user_id).language)
        )


async def easter_egg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    image_path = Path(__file__).resolve().parent.parent / "data" / "images" / "MonkeyAndTiger.png"

    if not image_path.exists():
        return

    with image_path.open("rb") as image:
        await update.message.reply_photo(
            photo=image,
            reply_to_message_id=update.message.message_id
        )