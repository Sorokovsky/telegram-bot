import os

class Config:
    _bot_token: str
    _openai_key: str
    _allowed_users: str

    def __init__(self: "Config") -> None:
        bot_token: str | None = os.environ.get("BOT_TOKEN")
        openai_key: str | None = os.environ.get("OPENAI_KEY")
        allowed_users: str | None = os.environ.get("ALLOWED_TELEGRAM_USER_IDS")
        if bot_token is None or openai_key is None or allowed_users is None:
            raise ValueError("Параметри з змінних оточення не завантажено")
        self._bot_token = bot_token
        self._openai_key = openai_key
        self._allowed_users = allowed_users

    def get_bot_token(self: "Config") -> str:
        return self._bot_token

    def get_openai_key(self: "Config") -> str:
        return self._openai_key

    def get_allowed_users(self: "Config") -> str:
        return self._allowed_users