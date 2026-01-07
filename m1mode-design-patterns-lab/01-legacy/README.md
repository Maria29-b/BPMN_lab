# 01 - Code Legacy 🔴

> **POINT DE DÉPART** : Ce code fonctionne mais est volontairement mal écrit !

## 📁 Fichiers

| Fichier | Description | Patterns à appliquer |
|---------|-------------|---------------------|
| `notification_legacy.py` | Service de notification monolithique | Singleton, Factory, Strategy |
| `workflow_legacy.py` | Gestion workflow avec if/elif | State, Command, Observer |

## 🔍 Étape 1 : Analyser le Code

### Installer Pylint

```bash
pip install pylint
```

### Analyser les fichiers

```bash
# Analyse notification
pylint notification_legacy.py

# Analyse workflow
pylint workflow_legacy.py
```

### Score attendu

| Fichier | Score Pylint | C'est normal ! |
|---------|-------------|----------------|
| notification_legacy.py | ~3/10 | ✅ Code smell volontaire |
| workflow_legacy.py | ~4/10 | ✅ Code smell volontaire |

## 🔍 Étape 2 : Générer les Diagrammes UML

### Installer Pyreverse (inclus avec Pylint)

```bash
# Générer diagrammes PNG
d

# Fichiers générés :
# - classes_Legacy.png
# - packages_Legacy.png
```

### Ce que vous devez voir

- **1 grosse classe `NotificationService`** avec toutes les méthodes
- **1 classe `LeaveRequest`** avec beaucoup de méthodes
- **Pas d'interfaces, pas d'héritage** = pas de polymorphisme

## 🐛 Code Smells à Identifier

### Dans `notification_legacy.py`

| Code Smell | Localisation | Problème |
|------------|--------------|----------|
| **God Class** | `NotificationService` | Une classe fait TOUT |
| **Switch Statement** | `send_notification()` | if/elif sur le canal |
| **Duplicate Code** | Validation dans chaque `_send_*` | Copier-coller |
| **Magic Strings** | `"email"`, `"sms"`, `"push"` | Pas de typage |
| **Global Config** | Variables en haut du fichier | Pas de Singleton |

### Dans `workflow_legacy.py`

| Code Smell | Localisation | Problème |
|------------|--------------|----------|
| **String-typed State** | `self.status = "draft"` | Pas d'enum/classe |
| **Switch Statement** | Chaque méthode de transition | if status != X |
| **No Undo** | Pas d'historique réversible | Impossible d'annuler |
| **Tight Coupling** | `_notify()` dans la classe | Pas d'Observer |

## 🎯 Votre Mission

1. **Exécuter** les fichiers pour voir qu'ils fonctionnent
2. **Analyser** avec Pylint et noter le score
3. **Générer** les diagrammes UML
4. **Identifier** les code smells listés ci-dessus
5. **Passer** à l'étape 02-singleton pour commencer le refactoring

## 📊 Checklist de Validation

- [ ] J'ai exécuté `python notification_legacy.py` avec succès
- [ ] J'ai exécuté `python workflow_legacy.py` avec succès
- [ ] J'ai obtenu un score Pylint < 5/10 pour chaque fichier
- [ ] J'ai généré les diagrammes UML
- [ ] J'ai identifié au moins 5 code smells
- [ ] Je comprends pourquoi ce code est "mauvais" (même s'il fonctionne)

## 💡 Ressources

- [Pylint Messages](https://pylint.readthedocs.io/en/latest/user_guide/messages/messages_overview.html)
- [Code Smells - Refactoring Guru](https://refactoring.guru/refactoring/smells)
- [SOLID Principles](https://www.digitalocean.com/community/conceptual-articles/s-o-l-i-d-the-first-five-principles-of-object-oriented-design)
