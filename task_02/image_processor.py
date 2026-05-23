"""Модуль для обработки и сжатия изображений."""
import os
from PIL import Image, UnidentifiedImageError
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ThumbnailGenerator:
    """Класс для пакетной генерации уменьшенных копий изображений."""
    def __init__(self, max_size: tuple = (150, 150)):
        self.max_size = max_size

    def create_thumbnail(self, source_path: str, destination_folder: str) -> bool:
        """Создает превью для одного изображения с сохранением пропорций."""
        try:
            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder, exist_ok=True)

            base_name = os.path.basename(source_path)
            output_path = os.path.join(destination_folder, f"thumb_{base_name}")

            with Image.open(source_path) as img:
                img.thumbnail(self.max_size)
                img.save(output_path, img.format)

            logging.info("Превью успешно создано: %s", output_path)
            return True

        except FileNotFoundError:
            logging.error("Файл не найден: %s", source_path)
        except UnidentifiedImageError:
            logging.error("Файл не является изображением: %s", source_path)
        except OSError as e:
            logging.error("Ошибка ввода-вывода при обработке %s: %s", source_path, e)
        return False

    def process_folder(self, source_folder: str, destination_folder: str):
        """Сканирует папку и обрабатывает все файлы популярных форматов."""
        valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')

        if not os.path.exists(source_folder):
            logging.error("Исходная папка не существует: %s", source_folder)
            return

        files = [f for f in os.listdir(source_folder) if f.lower().endswith(valid_extensions)]
        if not files:
            logging.warning("В папке %s не найдено подходящих картинок.", source_folder)
            return

        logging.info("Найдено %s файлов для обработки.", len(files))
        for file in files:
            full_path = os.path.join(source_folder, file)
            self.create_thumbnail(full_path, destination_folder)
