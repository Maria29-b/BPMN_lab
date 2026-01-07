"""
Module de notification TechFlow Solutions - VERSION FACTORY
==========================================================

Refactorisé avec le pattern Factory Method pour éliminer les if/elif.
"""

from config import Config
from notifier_factory import NotifierFactory

class NotificationService:
    """
    Service de notification refactorisé avec Factory.

    La logique d'envoi est déléguée aux notifiers créés par la Factory.
    """

    def __init__(self):
        # Configuration centralisée avec Singleton
        self.config = Config()

        # Compteurs pour statistiques
        self.sent_count = 0
        self.failed_count = 0
        self.email_count = 0
        self.sms_count = 0
        self.push_count = 0
        self.slack_count = 0

    def send_notification(self, recipient, message, channel, priority="normal",
                          attachments=None, retry_count=3):
        """
        Envoie une notification via le canal spécifié.

        ✅ Utilise la Factory pour créer le bon notifier
        ✅ Plus de if/elif géant !
        """
        # Validation commune
        if not recipient:
            print("ERREUR: Destinataire manquant")
            self.failed_count += 1
            return False

        if not message:
            print("ERREUR: Message manquant")
            self.failed_count += 1
            return False

        if len(message) > 5000:
            print("ERREUR: Message trop long (max 5000 caractères)")
            self.failed_count += 1
            return False

        # ✅ NOUVEAU : Utiliser la Factory au lieu du if/elif
        try:
            notifier = NotifierFactory.create(channel)
            success = notifier.send(recipient, message)
            if success:
                self.sent_count += 1
                # Incrémenter le compteur spécifique
                channel_name = notifier.get_channel_name()
                if hasattr(self, f"{channel_name}_count"):
                    setattr(self, f"{channel_name}_count", getattr(self, f"{channel_name}_count") + 1)
            else:
                self.failed_count += 1
            return success
        except ValueError as e:
            print(f"ERREUR: {e}")
            self.failed_count += 1
            return False

    def send_bulk(self, recipients, message, channel):
        """Envoi en masse - logique simplifiée"""
        success = 0
        for recipient in recipients:
            if self.send_notification(recipient, message, channel):
                success += 1
        return success

    def get_stats(self):
        """Statistiques"""
        return {
            "total_sent": self.sent_count,
            "total_failed": self.failed_count,
            "email_sent": self.email_count,
            "sms_sent": self.sms_count,
            "push_sent": self.push_count,
            "slack_sent": self.slack_count,
        }