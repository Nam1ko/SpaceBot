from domain.planets import PLANETS
from domain.translations import TRANSLATIONS


RUSSIAN_NAMES = {
    "меркурий": "mercury",
    "венера": "venus",
    "земля": "earth",
    "марс": "mars",
    "юпитер": "jupiter",
    "сатурн": "saturn",
    "уран": "uranus",
    "нептун": "neptune"
}


def get_planet(name):
    name = name.lower().strip()
    name = RUSSIAN_NAMES.get(name, name)

    if name not in PLANETS:
        return None

    return {
        "key": name,
        **PLANETS[name]
    }


def get_planet_list(language="ru"):
    translations = TRANSLATIONS.get(language, TRANSLATIONS["ru"])

    return [
        translations["planet_names"][key]
        for key in PLANETS
    ]