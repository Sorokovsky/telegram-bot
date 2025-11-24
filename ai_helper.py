from openai import OpenAI
import datetime


class OpenAIHelper:
    def __init__(self, config: dict):
        self.config = config

        self.client = OpenAI(
            api_key=config.get("api_key"),
            base_url=config.get("base_url", "https://api.openai.com/v1")
        )

        self.conversations = {}
        self.last_updated = {}

    def get_chat_response(self, chat_id: int, query: str) -> str:
        try:
            if chat_id not in self.conversations or self.__max_age_reached(chat_id):
                self.reset_chat_history(chat_id)

            self.last_updated[chat_id] = datetime.datetime.now()

            if len(self.conversations[chat_id]) > self.config["max_history_size"]:
                self.conversations[chat_id] = self.conversations[chat_id][-self.config["max_history_size"]:]

            self.__add_to_history(chat_id, "user", query)

            response = self.client.chat.completions.create(
                model=self.config["model"],
                messages=self.conversations[chat_id],
                temperature=self.config["temperature"],
                max_tokens=self.config["max_tokens"],
            )

            answer = response.choices[0].message.content
            self.__add_to_history(chat_id, "assistant", answer)

            if self.config.get('show_usage'):
                usage = response.usage
                answer += f"\n\n---\nTokens: {usage.total_tokens} (prompt {usage.prompt_tokens}, completion {usage.completion_tokens})"

            return answer

        except Exception as e:
            print(e)
            return "Тимчасова помилка, спробуй ще разик через пару секунд"

    def reset_chat_history(self, chat_id: int):
        self.conversations[chat_id] = [{"role": "system", "content": self.config["assistant_prompt"]}]

    def __add_to_history(self, chat_id: int, role: str, content: str):
        self.conversations[chat_id].append({"role": role, "content": content})

    def __max_age_reached(self, chat_id: int) -> bool:
        if chat_id not in self.last_updated:
            return True
        return datetime.datetime.now() - self.last_updated[chat_id] > datetime.timedelta(
            minutes=self.config["max_conversation_age_minutes"]
        )