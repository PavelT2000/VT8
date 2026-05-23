"""Модуль для автоматического резервного копирования директорий."""
import os
import zipfile
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class AutoArchiver:
    """Класс для создания резервных копий каталогов."""
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def backup_directory(self, target_dir: str) -> bool:
        """Упаковывает указанный каталог в zip-архив."""
        if not os.path.exists(target_dir):
            logging.error("Каталог для архивации не найден: %s", target_dir)
            return False

        dir_name = os.path.basename(os.path.normpath(target_dir))
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_name = f"backup_{dir_name}_{timestamp}.zip"
        archive_path = os.path.join(self.output_dir, archive_name)

        try:
            with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, _, files in os.walk(target_dir):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(
                            file_path, start=os.path.dirname(target_dir)
                        )
                        zipf.write(file_path, arcname)

            logging.info("Резервная копия успешно создана: %s", archive_path)
            return True
        except PermissionError:
            logging.error("Нет прав доступа для чтения/записи директорий.")
        except zipfile.BadZipFile as e:
            logging.error("Ошибка при формировании ZIP структуры: %s", e)
        return False
