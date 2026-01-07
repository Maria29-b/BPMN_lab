"""
Tests pour le code legacy.
Ces tests DOIVENT passer - le code legacy fonctionne, il est juste mal écrit !
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '01-legacy'))

from notification_legacy import NotificationService
from workflow_legacy import LeaveRequest, LeaveCalculator


class TestNotificationLegacy:
    """Tests du service de notification legacy"""

    def test_service_creation(self):
        """Le service doit pouvoir être créé"""
        service = NotificationService()
        assert service is not None
        assert service.sent_count == 0

    def test_send_email(self):
        """L'envoi d'email doit fonctionner"""
        service = NotificationService()
        result = service.send_notification(
            recipient="test@example.com",
            message="Test message",
            channel="email"
        )
        assert result is True
        assert service.sent_count == 1
        assert service.email_count == 1

    def test_send_sms(self):
        """L'envoi de SMS doit fonctionner"""
        service = NotificationService()
        result = service.send_notification(
            recipient="+33612345678",
            message="Test SMS",
            channel="sms"
        )
        assert result is True
        assert service.sms_count == 1

    def test_send_push(self):
        """L'envoi de push doit fonctionner"""
        service = NotificationService()
        result = service.send_notification(
            recipient="user_token",
            message="Test push",
            channel="push"
        )
        assert result is True
        assert service.push_count == 1

    def test_invalid_channel(self):
        """Un canal invalide doit retourner False"""
        service = NotificationService()
        result = service.send_notification(
            recipient="test@example.com",
            message="Test",
            channel="invalid_channel"
        )
        assert result is False
        assert service.failed_count == 1

    def test_missing_recipient(self):
        """Un destinataire manquant doit retourner False"""
        service = NotificationService()
        result = service.send_notification(
            recipient="",
            message="Test",
            channel="email"
        )
        assert result is False

    def test_stats(self):
        """Les statistiques doivent être correctes"""
        service = NotificationService()
        service.send_notification("test@example.com", "Test", "email")
        service.send_notification("+33612345678", "Test", "sms")

        stats = service.get_stats()
        assert stats["total_sent"] == 2
        assert stats["by_channel"]["email"] == 1
        assert stats["by_channel"]["sms"] == 1


class TestWorkflowLegacy:
    """Tests du workflow legacy"""

    def test_request_creation(self):
        """Une demande doit pouvoir être créée"""
        request = LeaveRequest(
            employee_id="EMP001",
            start_date="2024-12-20",
            end_date="2024-12-25",
            leave_type="CP"
        )
        assert request is not None
        assert request.status == "draft"

    def test_submit_from_draft(self):
        """Une demande en draft peut être soumise"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")
        result = request.submit()
        assert result is True
        assert request.status == "submitted"

    def test_cannot_submit_twice(self):
        """Une demande soumise ne peut pas être resoumise"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")
        request.submit()
        result = request.submit()  # Deuxième soumission
        assert result is False

    def test_full_approval_workflow(self):
        """Le workflow complet d'approbation doit fonctionner"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")

        assert request.submit() is True
        assert request.status == "submitted"

        assert request.start_manager_review() is True
        assert request.status == "manager_review"

        assert request.manager_approve("OK") is True
        assert request.status == "hr_review"

        assert request.hr_approve("Validé") is True
        assert request.status == "approved"

    def test_rejection_workflow(self):
        """Le workflow de rejet doit fonctionner"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")
        request.submit()
        request.start_manager_review()

        result = request.manager_reject("Période chargée")
        assert result is True
        assert request.status == "rejected"

    def test_cancel_from_draft(self):
        """Une demande en draft peut être annulée"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")
        result = request.cancel()
        assert result is True
        assert request.status == "cancelled"

    def test_cannot_cancel_approved(self):
        """Une demande approuvée ne peut pas être annulée"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")
        request.submit()
        request.start_manager_review()
        request.manager_approve()
        request.hr_approve()

        result = request.cancel()
        assert result is False
        assert request.status == "approved"

    def test_available_actions(self):
        """Les actions disponibles doivent être correctes selon l'état"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")

        assert "submit" in request.get_available_actions()
        assert "cancel" in request.get_available_actions()

        request.submit()
        assert "start_manager_review" in request.get_available_actions()

    def test_history(self):
        """L'historique doit être enregistré"""
        request = LeaveRequest("EMP001", "2024-12-20", "2024-12-25", "CP")
        request.submit()

        assert len(request.history) >= 2  # Création + Soumission


class TestLeaveCalculator:
    """Tests du calculateur de congés"""

    def test_cp_calculation(self):
        """Le calcul des CP doit fonctionner"""
        calculator = LeaveCalculator()
        result = calculator.calculate_days(
            "2024-12-20", "2024-12-25", "CP", employee_seniority=3
        )
        assert result["requested_days"] == 6
        assert result["available_days"] == 25
        assert result["is_valid"] is True

    def test_rtt_calculation(self):
        """Le calcul des RTT doit fonctionner"""
        calculator = LeaveCalculator()
        result = calculator.calculate_days(
            "2024-12-20", "2024-12-21", "RTT", employee_seniority=2
        )
        assert result["requested_days"] == 2
        assert result["available_days"] == 12
        assert result["is_valid"] is True


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
