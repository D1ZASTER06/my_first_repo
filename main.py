import os

def show_menu():
    print("=== Меню скриптов ===")
    print("1. Организация файлов")
    print("2. Обработка логов")
    print("3. Парсинг валют")
    print("4. Резервное копирование")
    print("0. Выход")

def run_script(choice):
    if choice == '1':
        os.system('python organize_files.py')
    elif choice == '2':
        os.system('python process_log.py')
    elif choice == '3':
        os.system('python currency_parser.py')
    elif choice == '4':
        os.system('python backup_folder.py')
    else:
        print("Неверный выбор")

if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("Выберите номер скрипта: ")
        if choice == '0':
            print("Выход из программы.")
            break
        run_script(choice)
        input("\nНажмите Enter, чтобы продолжить...")