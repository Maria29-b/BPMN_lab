import threading

class SingletonMeta(type):
    """Metaclass pour Singleton thread-safe"""
    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        # Double-check locking pour thread-safety
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Config(metaclass=SingletonMeta):
    """Configuration centralisée de l'application"""

    def __init__(self):
        # Email
        self.email_host = "smtp.techflow.com"
        self.email_port = 587
        self.email_user = "notifications@techflow.com"
        self.email_password = "super_secret_password"

        # SMS
        self.sms_api_key = "sk_live_xxxxxxxxxxxxx"
        self.sms_api_url = "https://api.sms-provider.com/send"

        # Push
        self.push_api_key = "pk_xxxxxxxxxxxxx"
        self.push_api_url = "https://api.push-provider.com/notify"

        # Slack
        self.slack_webhook_url = "https://hooks.slack.com/services/xxx/yyy/zzz"