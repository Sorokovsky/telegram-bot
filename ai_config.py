from config import Config


def get_openai_config(config: Config):
    return {
        'api_key': config.get_openai_key(),
        'show_usage': False,
        'max_history_size': 10,
        'max_conversation_age_minutes': 180,
        "base_url": "https://api.groq.com/openai/v1",
        'assistant_prompt': 'You are a helpful assistant.',
        'max_tokens': 2048,
        'model': 'llama-3.3-70b-versatile',
        'temperature': 0.7,
        'n_choices': 1,
        'presence_penalty': 0,
        'frequency_penalty': 0,
    }