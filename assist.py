import os
import sys
from colorama import Fore, Style, init
from dotenv import load_dotenv

# Инициализация colorama для работы цветов в Termux
init(autoreset=True)

# Загружаем API ключ из .env
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    print(Fore.RED + "❌ Ошибка: API ключ не найден. Убедись, что .env существует и содержит OPENAI_API_KEY")
    sys.exit(1)


def banner():
    print(Fore.CYAN + Style.BRIGHT + r"""
   ___   ____   ____   ____   ____  _________
  / _ | / __/  / __/  / __/  / __/ / ___/ __/
 / __ |_\ \   _\ \   _\ \   _\ \  / /__/ _/  
/_/ |_/___/  /___/  /___/  /___/  \___/___/  
                                            
    """)
    print(Fore.GREEN + Style.BRIGHT + "         🚀  ASSISTANT запущен!\n")


def menu():
    print(Fore.YELLOW + "Выбери действие:\n")
    print(Fore.GREEN + " [1] Генерация кода")
    print(Fore.GREEN + " [2] Анализ кода")
    print(Fore.RED + " [0] Выход\n")


def main():
    banner()

    while True:
        menu()
        choice = input(Fore.CYAN + "👉 Введи номер: ")

        if choice == "1":
            import generator
            generator.run(API_KEY)

        elif choice == "2":
            import analyzer
            analyzer.run(API_KEY)

        elif choice == "0":
            print(Fore.MAGENTA + "👋 Пока!")
            break

        else:
            print(Fore.RED + "❌ Неверный выбор, попробуй снова.")


if __name__ == "__main__":
    main()
