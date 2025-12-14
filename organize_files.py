import os
import shutil

# Папка для сортировки (можно изменить)
folder_to_sort = "Downloads"

# Категории файлов и их расширения
categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Archives": [".zip", ".rar", ".7z"]
}

def organize_files(folder_path):
    # Проверяем на существование папки
    if not os.path.exists(folder_path):
        print(f"Папка {folder_path} не найдена!")
        return

    # Проходим по всем файлам в папке
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Пропускаем папки
        if os.path.isdir(file_path):
            continue

        # Определяем категорию файла по расширению
        file_ext = os.path.splitext(filename)[1].lower()
        moved = False

        for category, extensions in categories.items():
            if file_ext in extensions:
                # Создаём папку для категории, если её нет
                category_folder = os.path.join(folder_path, category)
                os.makedirs(category_folder, exist_ok=True)

                # Перемещаем файл
                shutil.move(file_path, os.path.join(category_folder, filename))
                print(f"Перемещён: {filename} -> {category}")
                moved = True
                break

        if not moved:
            # Если категория не найдена, перемещаем в "Other"
            other_folder = os.path.join(folder_path, "Other")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, filename))
            print(f"Перемещён: {filename} -> Other")

if __name__ == "__main__":
    organize_files(folder_to_sort)
    print("Сортировка завершена!")