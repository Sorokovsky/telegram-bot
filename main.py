from config import Config
from ai_config import get_openai_config
from ai_helper import OpenAIHelper
from telegram_bot import ChatGPT3TelegramBot
from telegram_config import get_telegram_config

config = Config()

def main() -> None:
    openai_helper = OpenAIHelper(config=get_openai_config(config))
    telegram_bot = ChatGPT3TelegramBot(config=get_telegram_config(config), openai=openai_helper)
    telegram_bot.run()

if __name__ == "__main__":
    main()