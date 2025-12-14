import os
import zipfile
import logging
from datetime import datetime

# Папка для резервного копирования и папка для бэкапов
source_folder = "work_folder"
backup_folder = "backups"

# Настройка логирования
logging.basicConfig(filename='backup.log', level=logging.INFO, 
                    format='%(asctime)s - %(message)s')

def create_backup():
    # Проверяем, существует ли исходная папка
    if not os.path.exists(source_folder):
        logging.error(f"Папка {source_folder} не найдена!")
        print("Исходная папка не найдена!")
        return

    # Создаём папку для бэкапов, если её нет
    os.makedirs(backup_folder, exist_ok=True)

    # Формируем имя архива с датой
    today = datetime.now().strftime("%Y-%m-%d")
    backup_name = f"backup_{today}.zip"
    backup_path = os.path.join(backup_folder, backup_name)

    # Создаём zip-архив
    try:
        with zipfile.ZipFile(backup_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(source_folder):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, source_folder)
                    zipf.write(file_path, arcname)
                    print(f"Добавлен: {file_path}")

        logging.info(f"Резервная копия создана: {backup_path}")
        print(f"Бэкап создан: {backup_path}")

    except Exception as e:
        logging.error(f"Ошибка при создании архива: {e}")
        print("Ошибка при создании архива!")

if __name__ == "__main__":
    create_backup()