import os
import shutil

# функція для копіювання файлів з src_dir до destination_dir
def copy_files_recursive(src_dir, destination_dir):

    try:
        # перебрати всі елементи
        for entry in os.scandir(src_dir):
            if entry.is_dir():
              # якщо папка зайти рекурсивно
                copy_files_recursive(entry.path, destination_dir)

            elif entry.is_file():
                try:
                    # якщо файл взяти частину назви з розширенням без крапки і привести до нижнього регістру
                    ext = os.path.splitext(entry.name)[1][1:].lower()
                    # якщо немає розширення створити окрему папку для таких файлів
                    if not ext:
                        ext = "no_extension"

                    # створити папку із папки призначення і назви розщирення якщо ще не існує
                    target_dir = os.path.join(destination_dir, ext)
                    os.makedirs(target_dir, exist_ok=True)

                    # копіювати з метаданними
                    shutil.copy2(entry.path, target_dir)
                    print(f"Скопійовано {entry.path} -> {target_dir}")

                except Exception as e:
                    print(f"Помилка {entry.path}: {e}")

    except PermissionError:
        print(f"Немає дозволу {src_dir}")

    except FileNotFoundError:
        print(f"Не знайдено {src_dir}")


def main():
    # запитати шлях і назву папки
    src_dir = input("Введіть шлях до вихідної директорії: ").strip()
    dest_dir = input("Введіть шлях до директорії призначення (або натисніть Enter для 'dist'): ").strip()

    # якщо папку призначення не вказано то створити таку
    if not dest_dir:
        dest_dir = "dist"

    # якщо не існує за шляхом папки то вийти
    if not os.path.exists(src_dir):
        print(f"Вихідна директорія {src_dir} не існує")
        return
    
    # створити папку призначення
    os.makedirs(dest_dir, exist_ok=True)

    # копіювати
    print(f"Копіювання з {src_dir} у {dest_dir}...")
    copy_files_recursive(src_dir, dest_dir)
    print("Готово!")


if __name__ == "__main__":
    main()