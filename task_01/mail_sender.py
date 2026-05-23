"""Модуль для отправки электронных писем."""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

class MailSender:
    """Класс для безопасной отправки email через SMTP."""
    def __init__(self, smtp_server: str, smtp_port: int, email_user: str, email_password: str):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.email_user = email_user
        self.email_password = email_password

    def send_notification(self, to_email: str, name: str, subject: str, template: str) -> bool:
        """Отправляет кастомизированное письмо пользователю."""
        if not self.email_user or not self.email_password:
            logging.error("Учетные данные почты не заполнены в .env!")
            return False

        try:
            body = template.format(name=name)
            msg = MIMEMultipart()
            msg['From'] = self.email_user
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain', 'utf-8'))

            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port, timeout=10) as server:
                server.login(self.email_user, self.email_password)
                server.send_message(msg)

            logging.info("Письмо успешно отправлено на адрес: %s", to_email)
            return True
        except smtplib.SMTPAuthenticationError:
            logging.error("Ошибка авторизации! Проверьте логин и пароль приложения.")
        except smtplib.SMTPConnectError:
            logging.error("Не удалось подключиться к SMTP-серверу.")
        except smtplib.SMTPException as e:
            logging.error("Ошибка SMTP при отправке на %s: %s", to_email, e)
        return False
