"""
Tests pour le pattern Factory Method.
Ces tests valident l'implémentation de NotifierFactory.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '03-factory'))


class TestNotifierInterface:
    """Tests de l'interface Notifier"""

    def test_notifier_is_abstract(self):
        """Notifier doit être une classe abstraite"""
        from notifier_interface import Notifier

        try:
            notifier = Notifier()
            assert False, "Notifier ne doit pas être instanciable"
        except TypeError:
            pass  # Comportement attendu

    def test_notifier_has_send_method(self):
        """Notifier doit avoir une méthode send abstraite"""
        from notifier_interface import Notifier
        import inspect

        assert hasattr(Notifier, 'send')
        assert inspect.isabstract(Notifier)

    def test_notifier_has_get_channel_name(self):
        """Notifier doit avoir une méthode get_channel_name"""
        from notifier_interface import Notifier

        assert hasattr(Notifier, 'get_channel_name')


class TestConcreteNotifiers:
    """Tests des notifiers concrets"""

    def test_email_notifier_exists(self):
        """EmailNotifier doit exister"""
        from notifiers import EmailNotifier

        notifier = EmailNotifier()
        assert notifier is not None

    def test_email_notifier_channel_name(self):
        """EmailNotifier doit retourner 'email'"""
        from notifiers import EmailNotifier

        notifier = EmailNotifier()
        assert notifier.get_channel_name() == "email"

    def test_sms_notifier_exists(self):
        """SMSNotifier doit exister"""
        from notifiers import SMSNotifier

        notifier = SMSNotifier()
        assert notifier is not None

    def test_sms_notifier_channel_name(self):
        """SMSNotifier doit retourner 'sms'"""
        from notifiers import SMSNotifier

        notifier = SMSNotifier()
        assert notifier.get_channel_name() == "sms"

    def test_push_notifier_exists(self):
        """PushNotifier doit exister"""
        from notifiers import PushNotifier

        notifier = PushNotifier()
        assert notifier is not None

    def test_push_notifier_channel_name(self):
        """PushNotifier doit retourner 'push'"""
        from notifiers import PushNotifier

        notifier = PushNotifier()
        assert notifier.get_channel_name() == "push"

    def test_email_notifier_send(self):
        """EmailNotifier.send() doit fonctionner"""
        from notifiers import EmailNotifier

        notifier = EmailNotifier()
        result = notifier.send("test@example.com", "Test message")
        assert result is True

    def test_sms_notifier_send(self):
        """SMSNotifier.send() doit fonctionner"""
        from notifiers import SMSNotifier

        notifier = SMSNotifier()
        result = notifier.send("+33612345678", "Test SMS")
        assert result is True

    def test_push_notifier_send(self):
        """PushNotifier.send() doit fonctionner"""
        from notifiers import PushNotifier

        notifier = PushNotifier()
        result = notifier.send("device_token", "Test push")
        assert result is True


class TestNotifierFactory:
    """Tests de la Factory"""

    def test_factory_create_email(self):
        """Factory doit créer un EmailNotifier"""
        from notifier_factory import NotifierFactory
        from notifiers import EmailNotifier

        notifier = NotifierFactory.create("email")
        assert isinstance(notifier, EmailNotifier)

    def test_factory_create_sms(self):
        """Factory doit créer un SMSNotifier"""
        from notifier_factory import NotifierFactory
        from notifiers import SMSNotifier

        notifier = NotifierFactory.create("sms")
        assert isinstance(notifier, SMSNotifier)

    def test_factory_create_push(self):
        """Factory doit créer un PushNotifier"""
        from notifier_factory import NotifierFactory
        from notifiers import PushNotifier

        notifier = NotifierFactory.create("push")
        assert isinstance(notifier, PushNotifier)

    def test_factory_invalid_channel(self):
        """Factory doit lever une exception pour un canal invalide"""
        from notifier_factory import NotifierFactory

        try:
            NotifierFactory.create("invalid_channel")
            assert False, "Doit lever une exception"
        except ValueError as e:
            assert "inconnu" in str(e).lower() or "invalid" in str(e).lower()

    def test_factory_register_new_notifier(self):
        """Factory doit permettre d'enregistrer de nouveaux notifiers"""
        from notifier_factory import NotifierFactory
        from notifier_interface import Notifier

        class WhatsAppNotifier(Notifier):
            def send(self, recipient, message):
                return True

            def get_channel_name(self):
                return "whatsapp"

        NotifierFactory.register("whatsapp", WhatsAppNotifier)
        notifier = NotifierFactory.create("whatsapp")

        assert notifier.get_channel_name() == "whatsapp"


class TestFactoryWithNotifications:
    """Tests d'intégration Factory + envoi"""

    def test_send_via_factory(self):
        """Envoi de notification via Factory doit fonctionner"""
        from notifier_factory import NotifierFactory

        for channel in ["email", "sms", "push"]:
            notifier = NotifierFactory.create(channel)
            result = notifier.send("recipient", "message")
            assert result is True, f"Échec pour le canal {channel}"


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
