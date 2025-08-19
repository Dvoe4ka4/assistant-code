import os
import requests
import subprocess

API_URL = "https://api.openai.com/v1/chat/completions"

def run(api_key):
    print("\n🔍 Анализатор кода запущен!")
    print("Сейчас откроется редактор nano — вставь туда свой код и сохрани файл (CTRL+O, Enter, CTRL+X)\n")

    file_path = "code_to_check.py"

    # Создаём файл если его нет
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("# Вставь сюда свой код для анализа\n")

    # Открываем файл в nano
    subprocess.call(["nano", file_path])

    # Читаем содержимое файла
    with open(file_path, "r", encoding="utf-8") as f:
        user_code = f.read().strip()

    if not user_code or user_code.startswith("# Вставь сюда"):
        print("⚠️ Файл пустой. Нечего анализировать!")
        return

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Ты опытный Python-разработчик. Проверь код на ошибки, уязвимости и предложи улучшения."},
            {"role": "user", "content": user_code}
        ]
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        answer = response.json()["choices"][0]["message"]["content"]

        print("\n📊 Результаты анализа:\n")
        print(answer)
        print("\n" + "="*40 + "\n")

    except Exception as e:
        print("❌ Ошибка при запросе:", e)

    # Очищаем файл
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("# Вставь сюда свой код для анализа\n")

    print("✅ Файл code_to_check.py очищен.")
