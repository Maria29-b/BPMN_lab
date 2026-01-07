from notifier_interface import Notifier
from config import Config

class EmailNotifier(Notifier):
    def __init__(self):
        self.config = Config()  # Singleton pour la config

    def send(self, recipient: str, message: str) -> bool:
        try:
            # Logique email simplifiée
            subject = f"[Notification] {message[:50]}"
            print(f"📧 Envoi email à {recipient} via {self.config.email_host}:{self.config.email_port}")
            print(f"📧 Sujet: {subject}")
            print(f"📧 Corps: {message}")
            # Simulation : en vrai, utiliser smtplib
            return True
        except Exception as e:
            print(f"📧 Erreur email: {e}")
            return False

    def get_channel_name(self) -> str:
        return "email"

class SMSNotifier(Notifier):
    def __init__(self):
        self.config = Config()

    def send(self, recipient: str, message: str) -> bool:
        try:
            # Validation et troncature SMS
            if not recipient.startswith("+"):
                recipient = "+33" + recipient.lstrip("0")
            if len(message) > 160:
                message = message[:157] + "..."
            print(f"📱 Envoi SMS à {recipient}: {message}")
            print(f"📱 Via API: {self.config.sms_api_url}")
            return True
        except Exception as e:
            print(f"📱 Erreur SMS: {e}")
            return False

    def get_channel_name(self) -> str:
        return "sms"

class PushNotifier(Notifier):
    def __init__(self):
        self.config = Config()

    def send(self, recipient: str, message: str) -> bool:
        try:
            payload = {
                "to": recipient,
                "title": "TechFlow Notification",
                "body": message
            }
            print(f"🔔 Envoi push à {recipient}")
            print(f"🔔 Payload: {payload}")
            print(f"🔔 Via API: {self.config.push_api_url}")
            return True
        except Exception as e:
            print(f"🔔 Erreur push: {e}")
            return False

    def get_channel_name(self) -> str:
        return "push"