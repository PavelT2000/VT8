"""Главный модуль для генерации превью."""
import os
from image_processor import ThumbnailGenerator

def main():
    """Основная функция запуска генератора превью."""
    source_dir = "src_images"
    output_dir = "thumbnails"

    if not os.path.exists(source_dir):
        os.makedirs(source_dir)
        print(f"Создана папка '{source_dir}'. Поместите туда картинки.")
        return

    generator = ThumbnailGenerator(max_size=(200, 200))
    generator.process_folder(source_dir, output_dir)

if __name__ == "__main__":
    main()
