from domain.planets import PLANETS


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

    planet = PLANETS.get(name)

    if not planet:
        return None

    return planet


def get_planet_list():
    return [
        planet["name"]
        for planet in PLANETS.values()
    ]