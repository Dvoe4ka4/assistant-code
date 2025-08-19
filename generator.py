import requests

API_URL = "https://api.openai.com/v1/chat/completions"


def run(api_key):
    print("\n✍️ Генератор кода запущен!")
    print("Напиши, что нужно сделать (или 'exit' для выхода)\n")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    while True:
        prompt = input("👉 Запрос: ")

        if prompt.lower() in ["exit", "quit", "выход"]:
            print("🚪 Выход в меню...\n")
            break

        data = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": "Ты помощник по программированию. Если не можешь полностью решить задачу — опиши, что нужно дописать вручную."},
                {"role": "user", "content": prompt}
            ]
        }

        try:
            response = requests.post(API_URL, headers=headers, json=data)
            response.raise_for_status()
            answer = response.json()["choices"][0]["message"]["content"]
            print("\n📄 Сгенерированный код/ответ:\n")
            print(answer)
            print("\n" + "="*40 + "\n")

        except Exception as e:
            print("❌ Ошибка при запросе:", e)
