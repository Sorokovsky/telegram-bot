from config import Config


def get_telegram_config(config: Config):
    return {
        "token": config.get_bot_token(),
        "allowed_user_ids": config.get_allowed_users(),
    }