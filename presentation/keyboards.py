from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from domain.translations import TRANSLATIONS

def get_settings_keyboard(language):
    texts = TRANSLATIONS.get(language, TRANSLATIONS["ru"])

    keyboard = [
        [
            InlineKeyboardButton(
                texts["btn_language"],
                callback_data="settings_language"
            )
        ],
        [
            InlineKeyboardButton(
                texts["btn_rover"],
                callback_data="settings_rover"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)

def get_language_keyboard(language):
    texts = TRANSLATIONS.get(language, TRANSLATIONS["ru"])

    keyboard = [
        [
            InlineKeyboardButton(
                texts["btn_russian"],
                callback_data="language_ru"
            ),
            InlineKeyboardButton(
                texts["btn_english"],
                callback_data="language_en"
            )
        ],
        [
            InlineKeyboardButton(
                texts["btn_back"],
                callback_data="settings_back"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)

def get_rover_keyboard(language):
    texts = TRANSLATIONS.get(language, TRANSLATIONS["ru"])

    keyboard = [
        [
            InlineKeyboardButton(
                texts["btn_curiosity"],
                callback_data="rover_curiosity"
            ),
            InlineKeyboardButton(
                texts["btn_perseverance"],
                callback_data="rover_perseverance"
            )
        ],
        [
            InlineKeyboardButton(
                texts["btn_opportunity"],
                callback_data="rover_opportunity"
            ),
            InlineKeyboardButton(
                texts["btn_spirit"],
                callback_data="rover_spirit"
            )
        ],
        [
            InlineKeyboardButton(
                texts["btn_back"],
                callback_data="settings_back"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)