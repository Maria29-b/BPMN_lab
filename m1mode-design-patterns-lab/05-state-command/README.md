# 05 - Patterns State & Command 🟡

> **ÉTAPE 4** : Gérer les états proprement et permettre l'historique/Undo

## 🎯 Objectifs

1. **State Pattern** : Remplacer les if/elif de gestion d'états par des classes d'état
2. **Command Pattern** : Encapsuler les actions pour avoir un historique et la possibilité d'Undo

---

## 📝 Problème 1 : États gérés par strings (State)

```python
# ❌ AVANT : États = strings, transitions = if/elif partout
class LeaveRequest:
    def __init__(self):
        self.status = "draft"  # ❌ String !

    def submit(self):
        if self.status != "draft":  # ❌ if/elif
            return False
        self.status = "submitted"

    def get_available_actions(self):
        if self.status == "draft":      # ❌ ÉNORME if/elif
            return ["submit", "cancel"]
        elif self.status == "submitted":
            return ["start_manager_review", "cancel"]
        # ... 20 lignes de plus
```

## ✅ Solution : State Pattern

```python
# ✅ APRÈS : Chaque état est une classe qui connaît ses transitions
class LeaveRequest:
    def __init__(self):
        self.state = DraftState()  # ✅ Objet État

    def submit(self):
        self.state = self.state.submit(self)  # ✅ Délégation

    def get_available_actions(self):
        return self.state.get_available_actions()  # ✅ Polymorphisme
```

---

## 📝 Problème 2 : Pas d'historique ni Undo (Command)

```python
# ❌ AVANT : Actions directes, pas d'historique
def manager_approve(self, comment):
    self.status = "hr_review"  # ❌ Modification directe
    # Impossible de revenir en arrière !
```

## ✅ Solution : Command Pattern

```python
# ✅ APRÈS : Actions encapsulées dans des Commands
command = ApproveCommand(request, approver="manager", comment="OK")
command_manager.execute(command)  # Exécute et historise

# Plus tard...
command_manager.undo()  # Annule la dernière action !
```

---

## 📁 Fichiers à Créer

### 1. `states.py` - Interface et États Concrets

```python
from abc import ABC, abstractmethod

class RequestState(ABC):
    """Interface pour tous les états d'une demande"""

    @abstractmethod
    def get_name(self) -> str:
        """Retourne le nom de l'état"""
        pass

    @abstractmethod
    def get_available_actions(self) -> list:
        """Retourne les actions possibles dans cet état"""
        pass

    # Méthodes de transition - retournent le nouvel état
    def submit(self, request) -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "submit")

    def start_manager_review(self, request) -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "start_manager_review")

    def manager_approve(self, request, comment="") -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "manager_approve")

    def manager_reject(self, request, comment="") -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "manager_reject")

    def hr_approve(self, request, comment="") -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "hr_approve")

    def hr_reject(self, request, comment="") -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "hr_reject")

    def cancel(self, request) -> 'RequestState':
        raise InvalidTransitionError(self.get_name(), "cancel")


class InvalidTransitionError(Exception):
    """Exception levée quand une transition est invalide"""
    def __init__(self, current_state, action):
        super().__init__(f"Cannot {action} from state '{current_state}'")
        self.current_state = current_state
        self.action = action


class DraftState(RequestState):
    """État initial : Brouillon"""

    def get_name(self):
        return "draft"

    def get_available_actions(self):
        return ["submit", "cancel"]

    def submit(self, request):
        # TODO: Validation métier
        return SubmittedState()

    def cancel(self, request):
        return CancelledState()


class SubmittedState(RequestState):
    """État : Soumise, en attente de validation manager"""
    # TODO: Implémenter


class ManagerReviewState(RequestState):
    """État : En cours de validation manager"""
    # TODO: Implémenter


class HRReviewState(RequestState):
    """État : En cours de validation RH"""
    # TODO: Implémenter


class ApprovedState(RequestState):
    """État final : Approuvée"""

    def get_name(self):
        return "approved"

    def get_available_actions(self):
        return []  # État final, pas d'action possible


class RejectedState(RequestState):
    """État final : Refusée"""
    # TODO: Implémenter


class CancelledState(RequestState):
    """État final : Annulée"""
    # TODO: Implémenter
```

### 2. `commands.py` - Interface et Commands Concrètes

```python
from abc import ABC, abstractmethod
from datetime import datetime

class Command(ABC):
    """Interface pour toutes les commandes"""

    def __init__(self):
        self.executed_at = None
        self.can_undo = True

    @abstractmethod
    def execute(self) -> bool:
        """Exécute la commande"""
        pass

    @abstractmethod
    def undo(self) -> bool:
        """Annule la commande"""
        pass

    @abstractmethod
    def get_description(self) -> str:
        """Description de la commande pour l'historique"""
        pass


class SubmitCommand(Command):
    """Commande pour soumettre une demande"""

    def __init__(self, request):
        super().__init__()
        self.request = request
        self.previous_state = None

    def execute(self):
        self.previous_state = self.request.state
        try:
            self.request.submit()
            self.executed_at = datetime.now()
            return True
        except InvalidTransitionError:
            return False

    def undo(self):
        if self.previous_state:
            self.request.state = self.previous_state
            return True
        return False

    def get_description(self):
        return f"Submit request {self.request.id}"


class ApproveCommand(Command):
    """Commande pour approuver (manager ou RH)"""

    def __init__(self, request, approver: str, comment: str = ""):
        super().__init__()
        self.request = request
        self.approver = approver  # "manager" ou "hr"
        self.comment = comment
        self.previous_state = None
        self.previous_comment = None

    def execute(self):
        # TODO: Implémenter
        pass

    def undo(self):
        # TODO: Implémenter
        pass

    def get_description(self):
        return f"{self.approver.upper()} approve request {self.request.id}"


class RejectCommand(Command):
    """Commande pour refuser"""
    # TODO: Implémenter


class CancelCommand(Command):
    """Commande pour annuler"""
    # TODO: Implémenter
```

### 3. `command_manager.py` - Gestionnaire de Commandes

```python
class CommandManager:
    """Gestionnaire qui exécute les commandes et maintient l'historique"""

    def __init__(self):
        self.history = []
        self.undo_stack = []

    def execute(self, command: Command) -> bool:
        """Exécute une commande et l'ajoute à l'historique"""
        success = command.execute()
        if success:
            self.history.append(command)
            self.undo_stack.clear()  # Clear redo stack
        return success

    def undo(self) -> bool:
        """Annule la dernière commande"""
        if not self.history:
            return False

        command = self.history.pop()
        if command.can_undo:
            success = command.undo()
            if success:
                self.undo_stack.append(command)
            return success
        return False

    def redo(self) -> bool:
        """Refait la dernière commande annulée"""
        # TODO: Implémenter
        pass

    def get_history(self) -> list:
        """Retourne l'historique des commandes"""
        return [cmd.get_description() for cmd in self.history]

    def can_undo(self) -> bool:
        """Vérifie si on peut annuler"""
        return len(self.history) > 0 and self.history[-1].can_undo

    def can_redo(self) -> bool:
        """Vérifie si on peut refaire"""
        return len(self.undo_stack) > 0
```

---

## ✅ Critères de Validation

### State Pattern

1. **Plus de if/elif** pour les transitions :
```python
# Chaque état gère ses propres transitions
request.submit()  # DraftState.submit() retourne SubmittedState
request.manager_approve()  # ManagerReviewState.manager_approve() retourne HRReviewState
```

2. **Ajout d'un état sans modifier les autres** :
```python
class PendingDirectorApprovalState(RequestState):
    # Nouvel état intercalé sans toucher aux autres
    pass
```

3. **Actions disponibles via polymorphisme** :
```python
actions = request.state.get_available_actions()
# Chaque état retourne ses propres actions
```

### Command Pattern

1. **Historique complet** :
```python
manager.execute(SubmitCommand(request))
manager.execute(ApproveCommand(request, "manager"))

history = manager.get_history()
# ["Submit request 123", "MANAGER approve request 123"]
```

2. **Undo fonctionnel** :
```python
# État actuel : hr_review
manager.undo()
# État revenu à : manager_review
```

3. **Redo fonctionnel** :
```python
manager.redo()
# État revenu à : hr_review
```

4. **Score Pylint** : > 7/10 pour chaque fichier

---

## 📊 Commandes de Validation

```bash
# Tests
pytest tests/test_05_state_command.py -v

# Pylint
pylint states.py commands.py command_manager.py

# UML
pyreverse -o png -p StateCommand .
```

---

## 💡 Indices

<details>
<summary>Indice 1 : Délégation aux états</summary>

Au lieu de faire `if self.status == "draft": ...`, déléguez à l'état :
```python
def submit(self):
    self.state = self.state.submit(self)  # L'état gère la transition
```
Chaque classe d'état retourne le **nouvel état** approprié.
</details>

<details>
<summary>Indice 2 : Propriété pour compatibilité</summary>

Pour garder la compatibilité avec `request.status`, utilisez une `@property` qui appelle `self.state.get_name()`.
</details>

<details>
<summary>Indice 3 : Pattern Memento pour Undo</summary>

Pour pouvoir annuler une commande, sauvegardez l'état **avant** de l'exécuter dans des attributs de la commande (`self.previous_state`, etc.).
Le `undo()` restaure ces valeurs sauvegardées.
</details>

<details>
<summary>Indice 4 : Redo = re-exécuter</summary>

Le `redo()` du CommandManager doit :
1. Retirer la commande de `undo_stack`
2. Réexécuter la commande
3. La remettre dans `history`
</details>

---

## ➡️ Prochaine Étape

Une fois State et Command validés, passez à **06-solution-complete** pour voir l'intégration finale de tous les patterns.
