"""Главный модуль планировщика резервного копирования."""
import time
import schedule
from archiever import AutoArchiver

def main():
    """Основная функция управления расписанием бэкапов."""
    target_to_backup = "important_data"
    backup_store = "backups"

    archiver = AutoArchiver(output_dir=backup_store)

    def job():
        print("\n[Планировщик] Запуск регламентного архивирования...")
        archiver.backup_directory(target_to_backup)

    schedule.every(10).seconds.do(job)

    print(f"Планировщик запущен для каталога '{target_to_backup}'...")
    print("Для выхода нажмите Ctrl+C")

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nРабота планировщика остановлена пользователем.")

if __name__ == "__main__":
    main()
