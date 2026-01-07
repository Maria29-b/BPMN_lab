"""
Tests pour les patterns Strategy et Observer.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '04-strategy-observer'))


class TestLeaveStrategyInterface:
    """Tests de l'interface Strategy"""

    def test_strategy_is_abstract(self):
        """LeaveCalculationStrategy doit être abstraite"""
        from leave_strategy import LeaveCalculationStrategy

        try:
            strategy = LeaveCalculationStrategy()
            assert False, "Strategy ne doit pas être instanciable"
        except TypeError:
            pass

    def test_strategy_has_calculate(self):
        """Strategy doit avoir une méthode calculate"""
        from leave_strategy import LeaveCalculationStrategy

        assert hasattr(LeaveCalculationStrategy, 'calculate')

    def test_strategy_has_get_leave_type(self):
        """Strategy doit avoir une méthode get_leave_type"""
        from leave_strategy import LeaveCalculationStrategy

        assert hasattr(LeaveCalculationStrategy, 'get_leave_type')


class TestConcreteStrategies:
    """Tests des stratégies concrètes"""

    def test_cp_strategy_exists(self):
        """CPStrategy doit exister"""
        from leave_strategy import CPStrategy

        strategy = CPStrategy()
        assert strategy.get_leave_type() == "CP"

    def test_cp_strategy_basic_calculation(self):
        """CPStrategy doit calculer correctement"""
        from leave_strategy import CPStrategy

        strategy = CPStrategy()
        result = strategy.calculate("2024-12-20", "2024-12-25", seniority=3)

        assert "requested_days" in result
        assert "available_days" in result
        assert "is_valid" in result
        assert result["requested_days"] > 0

    def test_cp_strategy_seniority_bonus(self):
        """CPStrategy doit donner des jours bonus selon l'ancienneté"""
        from leave_strategy import CPStrategy

        strategy = CPStrategy()

        # Moins de 5 ans : 25 jours
        result_junior = strategy.calculate("2024-12-20", "2024-12-21", seniority=3)

        # Plus de 10 ans : 30 jours
        result_senior = strategy.calculate("2024-12-20", "2024-12-21", seniority=12)

        assert result_senior["available_days"] >= result_junior["available_days"]

    def test_rtt_strategy_exists(self):
        """RTTStrategy doit exister"""
        from leave_strategy import RTTStrategy

        strategy = RTTStrategy()
        assert strategy.get_leave_type() == "RTT"

    def test_rtt_strategy_calculation(self):
        """RTTStrategy doit calculer correctement"""
        from leave_strategy import RTTStrategy

        strategy = RTTStrategy()
        result = strategy.calculate("2024-12-20", "2024-12-21", seniority=2)

        assert result["available_days"] == 12  # RTT standard

    def test_maladie_strategy_exists(self):
        """MaladieStrategy doit exister"""
        from leave_strategy import MaladieStrategy

        strategy = MaladieStrategy()
        assert strategy.get_leave_type() == "maladie"


class TestStrategyFactory:
    """Tests de la StrategyFactory"""

    def test_factory_get_cp_strategy(self):
        """Factory doit retourner CPStrategy"""
        from strategy_factory import LeaveStrategyFactory
        from leave_strategy import CPStrategy

        strategy = LeaveStrategyFactory.get_strategy("CP")
        assert isinstance(strategy, CPStrategy)

    def test_factory_get_rtt_strategy(self):
        """Factory doit retourner RTTStrategy"""
        from strategy_factory import LeaveStrategyFactory
        from leave_strategy import RTTStrategy

        strategy = LeaveStrategyFactory.get_strategy("RTT")
        assert isinstance(strategy, RTTStrategy)

    def test_factory_invalid_type(self):
        """Factory doit lever une exception pour type invalide"""
        from strategy_factory import LeaveStrategyFactory

        try:
            LeaveStrategyFactory.get_strategy("invalid")
            assert False, "Doit lever une exception"
        except ValueError:
            pass

    def test_factory_register_new_strategy(self):
        """Factory doit permettre d'enregistrer de nouvelles stratégies"""
        from strategy_factory import LeaveStrategyFactory
        from leave_strategy import LeaveCalculationStrategy

        class ParentalStrategy(LeaveCalculationStrategy):
            def calculate(self, start, end, seniority):
                return {"requested_days": 1, "available_days": 365, "is_valid": True}

            def get_leave_type(self):
                return "parental"

        LeaveStrategyFactory.register("parental", ParentalStrategy)
        strategy = LeaveStrategyFactory.get_strategy("parental")
        assert strategy.get_leave_type() == "parental"


class TestObserverInterface:
    """Tests de l'interface Observer"""

    def test_observer_is_abstract(self):
        """WorkflowObserver doit être abstraite"""
        from observer import WorkflowObserver

        try:
            observer = WorkflowObserver()
            assert False, "Observer ne doit pas être instanciable"
        except TypeError:
            pass

    def test_observer_has_on_state_change(self):
        """Observer doit avoir on_state_change"""
        from observer import WorkflowObserver

        assert hasattr(WorkflowObserver, 'on_state_change')


class TestObservable:
    """Tests de la classe Observable"""

    def test_observable_add_observer(self):
        """Observable doit permettre d'ajouter des observers"""
        from observer import Observable, WorkflowObserver

        class TestObserver(WorkflowObserver):
            def __init__(self):
                self.called = False

            def on_state_change(self, request, old, new, ctx):
                self.called = True

        observable = Observable()
        observer = TestObserver()
        observable.add_observer(observer)

        assert observer in observable._observers

    def test_observable_remove_observer(self):
        """Observable doit permettre de retirer des observers"""
        from observer import Observable, WorkflowObserver

        class TestObserver(WorkflowObserver):
            def on_state_change(self, request, old, new, ctx):
                pass

        observable = Observable()
        observer = TestObserver()
        observable.add_observer(observer)
        observable.remove_observer(observer)

        assert observer not in observable._observers

    def test_observable_notify_observers(self):
        """Observable doit notifier tous les observers"""
        from observer import Observable, WorkflowObserver

        class TestObserver(WorkflowObserver):
            def __init__(self):
                self.notifications = []

            def on_state_change(self, request, old, new, ctx):
                self.notifications.append((old, new))

        observable = Observable()
        observer1 = TestObserver()
        observer2 = TestObserver()

        observable.add_observer(observer1)
        observable.add_observer(observer2)

        observable.notify_observers("draft", "submitted", {})

        assert len(observer1.notifications) == 1
        assert len(observer2.notifications) == 1
        assert observer1.notifications[0] == ("draft", "submitted")


class TestConcreteObservers:
    """Tests des observers concrets"""

    def test_logging_observer_exists(self):
        """LoggingObserver doit exister"""
        from notification_observers import LoggingObserver

        observer = LoggingObserver()
        assert observer is not None

    def test_logging_observer_on_state_change(self):
        """LoggingObserver doit logger les changements"""
        from notification_observers import LoggingObserver

        observer = LoggingObserver()

        # Créer un mock request
        class MockRequest:
            id = 123

        # Ne doit pas lever d'exception
        observer.on_state_change(MockRequest(), "draft", "submitted", {})


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
