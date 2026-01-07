"""
Tests pour les patterns State et Command.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '05-state-command'))


class TestStateInterface:
    """Tests de l'interface State"""

    def test_state_is_abstract(self):
        """RequestState doit être abstraite"""
        from states import RequestState

        try:
            state = RequestState()
            assert False, "State ne doit pas être instanciable"
        except TypeError:
            pass

    def test_state_has_get_name(self):
        """State doit avoir get_name"""
        from states import RequestState

        assert hasattr(RequestState, 'get_name')

    def test_state_has_get_available_actions(self):
        """State doit avoir get_available_actions"""
        from states import RequestState

        assert hasattr(RequestState, 'get_available_actions')


class TestConcreteStates:
    """Tests des états concrets"""

    def test_draft_state_name(self):
        """DraftState doit retourner 'draft'"""
        from states import DraftState

        state = DraftState()
        assert state.get_name() == "draft"

    def test_draft_state_available_actions(self):
        """DraftState doit avoir submit et cancel"""
        from states import DraftState

        state = DraftState()
        actions = state.get_available_actions()

        assert "submit" in actions
        assert "cancel" in actions

    def test_draft_state_submit_transition(self):
        """DraftState.submit() doit retourner SubmittedState"""
        from states import DraftState, SubmittedState

        state = DraftState()

        # Mock request
        class MockRequest:
            start_date = "2024-12-20"
            end_date = "2024-12-25"

        new_state = state.submit(MockRequest())
        assert isinstance(new_state, SubmittedState)

    def test_submitted_state_name(self):
        """SubmittedState doit retourner 'submitted'"""
        from states import SubmittedState

        state = SubmittedState()
        assert state.get_name() == "submitted"

    def test_approved_state_is_final(self):
        """ApprovedState ne doit avoir aucune action"""
        from states import ApprovedState

        state = ApprovedState()
        assert state.get_available_actions() == []

    def test_invalid_transition_raises_error(self):
        """Transition invalide doit lever InvalidTransitionError"""
        from states import ApprovedState, InvalidTransitionError

        state = ApprovedState()

        try:
            state.submit(None)
            assert False, "Doit lever InvalidTransitionError"
        except InvalidTransitionError as e:
            assert e.current_state == "approved"
            assert e.action == "submit"


class TestCommandInterface:
    """Tests de l'interface Command"""

    def test_command_is_abstract(self):
        """Command doit être abstraite"""
        from commands import Command

        try:
            cmd = Command()
            assert False, "Command ne doit pas être instanciable"
        except TypeError:
            pass

    def test_command_has_execute(self):
        """Command doit avoir execute"""
        from commands import Command

        assert hasattr(Command, 'execute')

    def test_command_has_undo(self):
        """Command doit avoir undo"""
        from commands import Command

        assert hasattr(Command, 'undo')

    def test_command_has_get_description(self):
        """Command doit avoir get_description"""
        from commands import Command

        assert hasattr(Command, 'get_description')


class TestConcreteCommands:
    """Tests des commandes concrètes"""

    def test_submit_command_exists(self):
        """SubmitCommand doit exister"""
        from commands import SubmitCommand

        class MockRequest:
            id = 123
            state = None

            def submit(self):
                pass

        cmd = SubmitCommand(MockRequest())
        assert cmd is not None

    def test_submit_command_description(self):
        """SubmitCommand doit avoir une description"""
        from commands import SubmitCommand

        class MockRequest:
            id = 123

        cmd = SubmitCommand(MockRequest())
        desc = cmd.get_description()

        assert "123" in desc or "submit" in desc.lower()


class TestCommandManager:
    """Tests du CommandManager"""

    def test_command_manager_creation(self):
        """CommandManager doit pouvoir être créé"""
        from command_manager import CommandManager

        manager = CommandManager()
        assert manager is not None
        assert manager.history == []

    def test_command_manager_execute(self):
        """CommandManager doit exécuter et historiser"""
        from command_manager import CommandManager
        from commands import Command

        class TestCommand(Command):
            def __init__(self):
                super().__init__()
                self.executed = False

            def execute(self):
                self.executed = True
                return True

            def undo(self):
                self.executed = False
                return True

            def get_description(self):
                return "Test command"

        manager = CommandManager()
        cmd = TestCommand()

        result = manager.execute(cmd)

        assert result is True
        assert cmd.executed is True
        assert len(manager.history) == 1

    def test_command_manager_undo(self):
        """CommandManager doit permettre l'undo"""
        from command_manager import CommandManager
        from commands import Command

        class TestCommand(Command):
            def __init__(self):
                super().__init__()
                self.value = 0

            def execute(self):
                self.value = 1
                return True

            def undo(self):
                self.value = 0
                return True

            def get_description(self):
                return "Test"

        manager = CommandManager()
        cmd = TestCommand()

        manager.execute(cmd)
        assert cmd.value == 1

        manager.undo()
        assert cmd.value == 0

    def test_command_manager_redo(self):
        """CommandManager doit permettre le redo"""
        from command_manager import CommandManager
        from commands import Command

        class TestCommand(Command):
            def __init__(self):
                super().__init__()
                self.value = 0

            def execute(self):
                self.value = 1
                return True

            def undo(self):
                self.value = 0
                return True

            def get_description(self):
                return "Test"

        manager = CommandManager()
        cmd = TestCommand()

        manager.execute(cmd)
        manager.undo()
        assert cmd.value == 0

        manager.redo()
        assert cmd.value == 1

    def test_command_manager_get_history(self):
        """CommandManager doit retourner l'historique"""
        from command_manager import CommandManager
        from commands import Command

        class TestCommand(Command):
            def __init__(self, name):
                super().__init__()
                self.name = name

            def execute(self):
                return True

            def undo(self):
                return True

            def get_description(self):
                return self.name

        manager = CommandManager()
        manager.execute(TestCommand("First"))
        manager.execute(TestCommand("Second"))

        history = manager.get_history()
        assert len(history) == 2
        assert "First" in history
        assert "Second" in history

    def test_command_manager_can_undo(self):
        """CommandManager.can_undo() doit être correct"""
        from command_manager import CommandManager
        from commands import Command

        class TestCommand(Command):
            def execute(self):
                return True

            def undo(self):
                return True

            def get_description(self):
                return "Test"

        manager = CommandManager()
        assert manager.can_undo() is False

        manager.execute(TestCommand())
        assert manager.can_undo() is True


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
