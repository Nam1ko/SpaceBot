from dataclasses import dataclass

@dataclass
class UserSettings:
    language: str = "ru"
    preferred_rover: str = "curiosity"