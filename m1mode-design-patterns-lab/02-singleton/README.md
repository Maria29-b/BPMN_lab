# 02 - Pattern Singleton 🟡

> **ÉTAPE 1** : Centraliser la configuration avec le pattern Singleton

## 🎯 Objectif

Remplacer les variables globales de configuration par un **Singleton thread-safe**.

## 📝 Le Problème dans le Code Legacy

```python
# ❌ AVANT : Variables globales dupliquées
EMAIL_HOST = "smtp.techflow.com"
EMAIL_PORT = 587
SMS_API_KEY = "sk_live_xxxxx"
# ... répétées dans chaque fichier qui en a besoin
```

## ✅ La Solution : Singleton

```python
# ✅ APRÈS : Configuration centralisée et unique
from config import Config

config = Config()  # Toujours la même instance
print(config.email_host)
print(config.sms_api_key)
```

## 📁 Fichier à Créer

Créez `config.py` avec :

1. Une **metaclass** `SingletonMeta` pour garantir l'unicité
2. Un **verrou** (`threading.Lock`) pour la thread-safety
3. Une classe `Config` qui utilise cette metaclass
4. Toutes les **configurations** centralisées

## 🔧 Structure Attendue

```python
import threading

class SingletonMeta(type):
    """Metaclass pour Singleton thread-safe"""
    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        # TODO: Implémenter le pattern Singleton
        pass


class Config(metaclass=SingletonMeta):
    """Configuration centralisée de l'application"""

    def __init__(self):
        # Email
        self.email_host = "smtp.techflow.com"
        self.email_port = 587
        # ... autres configurations
```

## ✅ Critères de Validation

1. **Test d'unicité** :
```python
config1 = Config()
config2 = Config()
assert config1 is config2  # Même instance !
```

2. **Score Pylint** : > 8/10 pour `config.py`

3. **Diagramme UML** : 2 classes (SingletonMeta + Config)

## 📊 Commandes de Validation

```bash
# Vérifier que les tests passent
pytest tests/test_02_singleton.py -v

# Vérifier le score Pylint
pylint config.py

# Générer le diagramme
pyreverse -o png -p Singleton config.py
```

## 💡 Indices

<details>
<summary>Indice 1 : Double-check locking</summary>

Le pattern "double-check locking" vérifie deux fois si l'instance existe :
1. Une première fois **sans** le verrou (performance)
2. Une deuxième fois **avec** le verrou (thread-safety)

Recherchez "python singleton double check locking" pour comprendre pourquoi.
</details>

<details>
<summary>Indice 2 : La méthode magique `__call__`</summary>

Dans une metaclass, `__call__` est appelée quand on "appelle" la classe pour créer une instance.
C'est là que vous devez intercepter la création pour retourner l'instance existante.

```python
# Quand on écrit :
config = Config()
# Python appelle en réalité :
config = SingletonMeta.__call__(Config)
```
</details>

<details>
<summary>Indice 3 : `super().__call__`</summary>

Pour vraiment créer l'instance (une seule fois), utilisez `super().__call__(*args, **kwargs)`.
</details>

## ➡️ Prochaine Étape

Une fois le Singleton validé, passez à **03-factory** pour créer les différents types de notifiers.
