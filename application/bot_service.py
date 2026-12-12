from infrastructure.settings_repository import SettingsRepository

class BotService:
    def __init__(self):
        self.settings_repository = SettingsRepository()

    def get_user_settings(self, user_id):
        return self.settings_repository.get_settings(user_id)

    def update_language(self, user_id, language):
        settings = self.get_user_settings(user_id)
        settings.language = language
        self.settings_repository.save_settings(user_id, settings)

    def update_rover(self, user_id, rover):
        settings = self.get_user_settings(user_id)
        settings.preferred_rover = rover
        self.settings_repository.save_settings(user_id, settings)