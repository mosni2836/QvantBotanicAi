import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# Путь к .env файлу
ENV_FILE = Path(".env")

def ensure_env_file():
    """Создаёт .env файл с шаблоном, если его нет."""
    if not ENV_FILE.exists():
        ENV_FILE.write_text(
            "# Конфигурация ИИ-агента\n"
            "AI_API_KEY=ваш_ключ_aitunnel\n"
            "AI_MODEL_ID=gpt-5-nano\n"
            "AI_BASE_URL=https://api.aitunnel.ru/v1/\n"
        )
        print(f"Создан файл {ENV_FILE.name}. Укажите в нём ваш API-ключ и запустите скрипт снова.")
        exit(0)

# Создаём .env если нужно и загружаем переменные
ensure_env_file()
load_dotenv()

# Читаем настройки из .env
API_KEY = os.getenv("AI_API_KEY")
MODEL_ID = os.getenv("AI_MODEL_ID", "gpt-5-nano")
BASE_URL = os.getenv("AI_BASE_URL", "https://api.aitunnel.ru/v1/")

# Инициализация клиента
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# История диалога
messages = [{"role": "system", "content": "Ты полезный ИИ-ассистент. Отвечай кратко и по существу."}]

def get_response(user_message: str) -> str:
    messages.append({"role": "user", "content": user_message})
    response = client.chat.completions.create(model=MODEL_ID, messages=messages)
    assistant_message = response.choices[0].message.content
    messages.append({"role": "assistant", "content": assistant_message})
    return assistant_message

def main():
    print("=" * 40)
    print(f"  Консольный ИИ-агент ({MODEL_ID})")
    print("  Введите 'выход' для завершения")
    print("=" * 40)
    while True:
        user_input = input("\nВы: ").strip()
        if user_input.lower() in ('выход', 'quit', 'exit', 'q'):
            print("До свидания!"); break
        if not user_input: continue
        try:
            print(f"ИИ: {get_response(user_input)}")
        except Exception as e:
            print(f"Ошибка при обращении к API: {e}")

if __name__ == "__main__":
    main()