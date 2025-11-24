# bot.py
import telegram.constants as constants
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
    MessageHandler,
    filters,
)

from ai_helper import OpenAIHelper


class ChatGPT3TelegramBot:
    def __init__(self, config: dict, openai: OpenAIHelper):
        self.config = config
        self.openai = openai
        self.disallowed_message = "Вибачте, але цей чат-бот не для вас."

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            "Вітаю у СорокЧат Боті!\nНапишіть /help для довідки"
        )

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(
            "/start — привітання\n"
            "/reset — почати діалог спочатку\n"
            "/help — це меню\n\n"
            "Просто пишіть повідомлення — я відповім за допомогою ШІ",
            disable_web_page_preview=True
        )

    async def reset(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        if not await self.is_allowed(update):
            await self._disallowed(update)

        chat_id = update.effective_chat.id
        self.openai.reset_chat_history(chat_id)
        await update.message.reply_text("Діалог скинуто!")

    async def prompt(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        if not await self.is_allowed(update):
            await self._disallowed(update)

        chat_id = update.effective_chat.id
        user_message = update.message.text

        await context.bot.send_chat_action(chat_id=chat_id, action=constants.ChatAction.TYPING)

        response = self.openai.get_chat_response(chat_id=chat_id, query=user_message)

        await update.message.reply_text(
            text=response,
            disable_web_page_preview=True
        )

    async def _disallowed(self, update: Update):
        await update.message.reply_text(self.disallowed_message)

    async def is_allowed(self, update: Update) -> bool:
        if self.config.get("allowed_user_ids") == "*":
            return True

        allowed = self.config.get("allowed_user_ids", "")
        allowed_ids = [x.strip() for x in allowed.split(",") if x.strip()]
        user_id = str(update.effective_user.id)

        return user_id in allowed_ids

    def run(self):
        app = ApplicationBuilder().token(self.config["token"]).build()

        app.add_handler(CommandHandler("start", self.start))
        app.add_handler(CommandHandler("help", self.help_command))
        app.add_handler(CommandHandler("reset", self.reset))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.prompt))

        print("Бот запущений! Натисни Ctrl+C для зупинки")
        app.run_polling(drop_pending_updates=True)