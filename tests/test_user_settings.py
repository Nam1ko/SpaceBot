import unittest
import tempfile

from pathlib import Path
from domain.user_settings import UserSettings
from infrastructure.settings_repository import SettingsRepository

class TestUserSettings(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.repository = SettingsRepository()
        self.repository.file_path = Path(self.temp_dir.name) / "user_settings.json"
        self.repository.file_path.write_text("{}", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_and_get_settings(self):
        settings = UserSettings(
            language="en",
            preferred_rover="perseverance"
        )

        self.repository.save_settings(12345, settings)
        result = self.repository.get_settings(12345)

        self.assertEqual(result.language, "en")
        self.assertEqual(result.preferred_rover, "perseverance")

    def test_default_settings(self):
        settings = self.repository.get_settings(12345)

        self.assertEqual(settings.language, "ru")
        self.assertEqual(settings.preferred_rover, "curiosity")

    def test_update_language(self):
        from application.bot_service import BotService

        service = BotService()
        service.settings_repository = self.repository

        service.update_language(12345, "en")

        settings = service.get_user_settings(12345)

        self.assertEqual(settings.language, "en")

    def test_update_rover(self):
        from application.bot_service import BotService

        service = BotService()
        service.settings_repository = self.repository

        service.update_rover(12345, "perseverance")

        settings = service.get_user_settings(12345)

        self.assertEqual(settings.preferred_rover, "perseverance")

if __name__ == "__main__":
    unittest.main()