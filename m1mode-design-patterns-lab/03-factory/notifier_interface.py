from abc import ABC, abstractmethod

class Notifier(ABC):
    """Interface commune pour tous les types de notification.

    Tous les notifiers (Email, SMS, etc.) doivent implémenter ces méthodes.
    """

    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        """Envoie une notification et retourne True si succès, False sinon."""
        pass

    @abstractmethod
    def get_channel_name(self) -> str:
        """Retourne le nom du canal (ex. 'email')."""
        pass