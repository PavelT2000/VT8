"""Главный модуль для запуска рассылки."""
import os
from dotenv import load_dotenv
from db_manager import DBManager
from mail_sender import MailSender

load_dotenv()

def main():
    """Основная функция управления рассылкой."""
    smtp_server = os.getenv("SMTP_SERVER", "smtp.yandex.ru")
    smtp_port = int(os.getenv("SMTP_PORT", "465"))
    email_user = os.getenv("EMAIL_USER", "")
    email_password = os.getenv("EMAIL_PASSWORD", "")

    db = DBManager("subscribers.db")
    db.init_db()

    sender = MailSender(smtp_server, smtp_port, email_user, email_password)
    subscribers = db.get_subscribers()

    if not subscribers:
        print("Список получателей пуст.")
        return

    subject = "Полезное обновление нашего сайта!"
    email_template = (
        "Здравствуйте, {name}!\n\n"
        "Мы подготовили новые материалы. Спасибо, что вы с нами!"
    )

    print(f"Запуск рассылки для {len(subscribers)} адресатов...")
    for email, name in subscribers:
        sender.send_notification(email, name, subject, email_template)

if __name__ == "__main__":
    main()
