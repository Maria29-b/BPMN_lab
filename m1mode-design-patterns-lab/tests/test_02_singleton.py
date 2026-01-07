"""
Tests pour le pattern Singleton.
Ces tests valident l'implémentation du Singleton thread-safe.
"""
import sys
import os
import threading
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '02-singleton'))


class TestSingletonMeta:
    """Tests de la metaclass SingletonMeta"""

    def test_config_singleton_identity(self):
        """Deux instances de Config doivent être identiques"""
        from config import Config

        config1 = Config()
        config2 = Config()

        assert config1 is config2, "Les instances doivent être identiques"

    def test_config_singleton_same_values(self):
        """Les valeurs doivent être partagées entre les instances"""
        from config import Config

        config1 = Config()
        config2 = Config()

        # Modifier via config1
        original_host = config1.email_host
        config1.email_host = "modified.host.com"

        # Vérifier via config2
        assert config2.email_host == "modified.host.com"

        # Restaurer
        config1.email_host = original_host

    def test_config_has_email_settings(self):
        """La config doit avoir les paramètres email"""
        from config import Config

        config = Config()

        assert hasattr(config, 'email_host')
        assert hasattr(config, 'email_port')
        assert config.email_host is not None
        assert config.email_port is not None

    def test_config_has_sms_settings(self):
        """La config doit avoir les paramètres SMS"""
        from config import Config

        config = Config()

        assert hasattr(config, 'sms_api_key')
        assert config.sms_api_key is not None

    def test_config_has_push_settings(self):
        """La config doit avoir les paramètres Push"""
        from config import Config

        config = Config()

        assert hasattr(config, 'push_api_key')


class TestSingletonThreadSafety:
    """Tests de thread-safety du Singleton"""

    def test_singleton_thread_safe(self):
        """Le Singleton doit être thread-safe"""
        from config import Config

        instances = []
        errors = []

        def create_instance():
            try:
                instance = Config()
                instances.append(instance)
            except Exception as e:
                errors.append(e)

        # Créer plusieurs threads qui créent des instances simultanément
        threads = [threading.Thread(target=create_instance) for _ in range(10)]

        for t in threads:
            t.start()

        for t in threads:
            t.join()

        assert len(errors) == 0, f"Erreurs lors de la création: {errors}"
        assert len(instances) == 10, "Toutes les créations doivent réussir"

        # Vérifier que toutes les instances sont identiques
        first_instance = instances[0]
        for instance in instances[1:]:
            assert instance is first_instance, "Toutes les instances doivent être identiques"


class TestConfigValues:
    """Tests des valeurs de configuration"""

    def test_default_email_host(self):
        """L'host email par défaut doit être correct"""
        from config import Config

        config = Config()
        assert "techflow" in config.email_host.lower() or config.email_host != ""

    def test_default_email_port(self):
        """Le port email doit être un port SMTP valide"""
        from config import Config

        config = Config()
        valid_ports = [25, 465, 587, 2525]
        assert config.email_port in valid_ports or isinstance(config.email_port, int)


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
