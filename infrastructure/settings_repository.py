import json
from pathlib import Path

from domain.user_settings import UserSettings

class SettingsRepository:
    def __init__(self):
        self.file_path = Path(__file__).resolve().parent.parent / "data" / "user_settings.json"
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            self.file_path.write_text("{}", encoding="utf-8")

    def _load_data(self):
        content = self.file_path.read_text(encoding="utf-8")

        if not content.strip():
            return {}

        return json.loads(content)

    def get_settings(self, user_id):
        data = self._load_data()
        settings = data.get(str(user_id), {})

        return UserSettings(
            language=settings.get("language", "ru"),
            preferred_rover=settings.get("preferred_rover", "curiosity")
        )

    def save_settings(self, user_id, settings):
        data = self._load_data()

        data[str(user_id)] = {
            "language": settings.language,
            "preferred_rover": settings.preferred_rover
        }

        self.file_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=4),
            encoding="utf-8"
        )