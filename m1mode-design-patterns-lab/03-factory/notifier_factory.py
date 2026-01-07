from notifiers import EmailNotifier, SMSNotifier, PushNotifier
from notifier_interface import Notifier

class NotifierFactory:
    """Factory pour créer des instances de Notifier basées sur le canal.

    Permet d'ajouter de nouveaux canaux sans modifier le code existant.
    """

    # Dictionnaire mapping canal -> classe
    _notifiers = {
        "email": EmailNotifier,
        "sms": SMSNotifier,
        "push": PushNotifier,
    }

    @classmethod
    def create(cls, channel: str) -> Notifier:
        """Crée et retourne une instance du notifier approprié."""
        notifier_class = cls._notifiers.get(channel.lower())  # Insensible à la casse
        if notifier_class is None:
            raise ValueError(f"Canal inconnu: {channel}")
        return notifier_class()  # Crée une instance

    @classmethod
    def register(cls, channel: str, notifier_class):
        """Enregistre un nouveau type de notifier (pour extension dynamique)."""
        cls._notifiers[channel.lower()] = notifier_class