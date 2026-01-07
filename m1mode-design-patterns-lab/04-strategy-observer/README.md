# 04 - Patterns Strategy & Observer 🟡

> **ÉTAPE 3** : Ajouter des comportements interchangeables et des notifications découplées

## 🎯 Objectifs

1. **Strategy Pattern** : Rendre les algorithmes de calcul de congés interchangeables
2. **Observer Pattern** : Découpler les notifications de la logique métier

---

## 📝 Problème 1 : Calculs avec if/elif (Strategy)

```python
# ❌ AVANT : if/elif géant dans LeaveCalculator
def calculate_days(self, leave_type, ...):
    if leave_type == "CP":
        # ... règles CP
    elif leave_type == "RTT":
        # ... règles RTT
    elif leave_type == "maladie":
        # ... règles maladie
    # Ajouter un type = modifier cette méthode !
```

## ✅ Solution : Strategy Pattern

```python
# ✅ APRÈS : Chaque stratégie encapsule ses règles
strategy = LeaveStrategyFactory.get_strategy("CP")
result = strategy.calculate(start_date, end_date, seniority)

# Ajouter un type = créer une nouvelle stratégie (Open/Closed ✓)
```

---

## 📝 Problème 2 : Notifications couplées (Observer)

```python
# ❌ AVANT : Notifications dans la logique métier
def submit(self):
    self.status = "submitted"
    # ❌ Couplage fort !
    self._notify("Nouvelle demande", ["manager@techflow.com"])
    print("📧 NOTIFICATION...")  # ❌ Hardcodé !
```

## ✅ Solution : Observer Pattern

```python
# ✅ APRÈS : Observers découplés
request.add_observer(EmailNotificationObserver())
request.add_observer(SlackNotificationObserver())
request.add_observer(LoggingObserver())

request.submit()  # Les observers sont notifiés automatiquement
```

---

## 📁 Fichiers à Créer

### 1. `leave_strategy.py` - Interface et Stratégies

```python
from abc import ABC, abstractmethod

class LeaveCalculationStrategy(ABC):
    """Interface pour les stratégies de calcul"""

    @abstractmethod
    def calculate(self, start_date: str, end_date: str,
                  seniority: int) -> dict:
        """Calcule les jours disponibles et demandés"""
        pass

    @abstractmethod
    def get_leave_type(self) -> str:
        """Retourne le type de congé"""
        pass


class CPStrategy(LeaveCalculationStrategy):
    """Stratégie pour les Congés Payés"""

    def calculate(self, start_date, end_date, seniority):
        # TODO: Implémenter la logique CP
        # - seniority < 1 : prorata
        # - seniority < 5 : 25 jours
        # - seniority < 10 : 27 jours
        # - seniority >= 10 : 30 jours
        pass

    def get_leave_type(self):
        return "CP"


class RTTStrategy(LeaveCalculationStrategy):
    """Stratégie pour les RTT"""
    # TODO: Implémenter


class MaladieStrategy(LeaveCalculationStrategy):
    """Stratégie pour les arrêts maladie"""
    # TODO: Implémenter


class SansSoldeStrategy(LeaveCalculationStrategy):
    """Stratégie pour les congés sans solde"""
    # TODO: Implémenter
```

### 2. `strategy_factory.py` - Factory pour les Stratégies

```python
from leave_strategy import (CPStrategy, RTTStrategy,
                            MaladieStrategy, SansSoldeStrategy)

class LeaveStrategyFactory:
    """Factory pour créer la bonne stratégie de calcul"""

    _strategies = {
        "CP": CPStrategy,
        "RTT": RTTStrategy,
        "maladie": MaladieStrategy,
        "sans_solde": SansSoldeStrategy,
    }

    @classmethod
    def get_strategy(cls, leave_type: str) -> LeaveCalculationStrategy:
        """Retourne la stratégie appropriée"""
        # TODO: Implémenter
        pass

    @classmethod
    def register(cls, leave_type: str, strategy_class):
        """Enregistre une nouvelle stratégie"""
        pass
```

### 3. `observer.py` - Interface Observer

```python
from abc import ABC, abstractmethod

class WorkflowObserver(ABC):
    """Interface pour les observers de workflow"""

    @abstractmethod
    def on_state_change(self, request, old_state: str,
                        new_state: str, context: dict):
        """Appelé quand l'état de la demande change"""
        pass


class Observable:
    """Mixin pour rendre une classe observable"""

    def __init__(self):
        self._observers = []

    def add_observer(self, observer: WorkflowObserver):
        """Ajoute un observer"""
        # TODO: Implémenter
        pass

    def remove_observer(self, observer: WorkflowObserver):
        """Retire un observer"""
        pass

    def notify_observers(self, old_state, new_state, context=None):
        """Notifie tous les observers"""
        # TODO: Implémenter
        pass
```

### 4. `notification_observers.py` - Observers Concrets

```python
from observer import WorkflowObserver

class EmailNotificationObserver(WorkflowObserver):
    """Observer qui envoie des emails"""

    def __init__(self, notifier_factory):
        self.notifier_factory = notifier_factory

    def on_state_change(self, request, old_state, new_state, context):
        # TODO: Déterminer les destinataires selon la transition
        # TODO: Utiliser NotifierFactory pour envoyer l'email
        pass


class SlackNotificationObserver(WorkflowObserver):
    """Observer qui envoie des notifications Slack"""
    # TODO: Implémenter


class LoggingObserver(WorkflowObserver):
    """Observer qui log les changements"""

    def on_state_change(self, request, old_state, new_state, context):
        print(f"📝 LOG: Request {request.id}: {old_state} → {new_state}")
```

---

## ✅ Critères de Validation

### Strategy Pattern

1. **Plus de if/elif** dans le calcul :
```python
# Ce code doit fonctionner sans if/elif
strategy = LeaveStrategyFactory.get_strategy(leave_type)
result = strategy.calculate(start, end, seniority)
```

2. **Ajout d'un type sans modifier le code existant** :
```python
class CongeParentalStrategy(LeaveCalculationStrategy):
    # ... implémentation

LeaveStrategyFactory.register("parental", CongeParentalStrategy)
```

### Observer Pattern

1. **Notifications découplées** :
```python
request = LeaveRequest(...)
request.add_observer(EmailNotificationObserver())
request.add_observer(LoggingObserver())

request.submit()  # Observers notifiés automatiquement
```

2. **Ajout d'un observer sans modifier LeaveRequest** :
```python
class TeamsNotificationObserver(WorkflowObserver):
    # ... implémentation

request.add_observer(TeamsNotificationObserver())
```

3. **Score Pylint** : > 7/10 pour chaque fichier

---

## 📊 Commandes de Validation

```bash
# Tests
pytest tests/test_04_strategy_observer.py -v

# Pylint
pylint leave_strategy.py strategy_factory.py observer.py notification_observers.py

# UML
pyreverse -o png -p StrategyObserver .
```

---

## 💡 Indices

<details>
<summary>Indice 1 : Calcul des jours</summary>

Pour calculer le nombre de jours entre deux dates, utilisez `datetime.strptime()` pour parser les strings et faites la différence.
Pensez aux jours ouvrés : `weekday() < 5` = jour de semaine.
</details>

<details>
<summary>Indice 2 : Héritage multiple en Python</summary>

Pour que `LeaveRequest` soit observable, elle peut hériter de `Observable` :
```python
class LeaveRequest(Observable):
    def __init__(self, ...):
        Observable.__init__(self)  # N'oubliez pas d'initialiser le parent !
```
</details>

<details>
<summary>Indice 3 : Où notifier les observers ?</summary>

Appelez `notify_observers()` à chaque changement d'état, après avoir modifié `self.status`.
Gardez l'ancien état avant de le modifier pour pouvoir le passer aux observers.
</details>

<details>
<summary>Indice 4 : Structure du dictionnaire de règles</summary>

Vous pouvez utiliser un tuple `(old_state, new_state)` comme clé de dictionnaire pour mapper chaque transition vers ses destinataires.
</details>

---

## ➡️ Prochaine Étape

Une fois Strategy et Observer validés, passez à **05-state-command** pour le pattern State et l'historique avec Undo.
