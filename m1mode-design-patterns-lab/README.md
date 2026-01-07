# M1MODE - Lab Design Patterns 🏗️

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Pylint](https://img.shields.io/badge/Pylint-Enabled-green.svg)](https://pylint.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Cours M1MODE - Modélisation BPMN et Software Patterns**
> École IT - Master 1

## 🎯 Objectif

Ce repository contient du **code legacy volontairement mal écrit** que vous allez **refactorer progressivement** en appliquant les Design Patterns GoF.

Vous utiliserez **3 outils** pour mesurer votre progression :
- **Pylint** : Score de qualité (objectif : passer de 3/10 à 8+/10)
- **Pyreverse** : Diagrammes UML (voir la structure évoluer)
- **PyUML VSCode** : Visualisation en temps réel

## 📁 Structure du Projet

```
m1mode-design-patterns-lab/
├── 01-legacy/                   # 🔴 Code "qui pue" - POINT DE DÉPART
│   ├── notification_legacy.py   # Service de notification monolithique
│   ├── workflow_legacy.py       # Gestion workflow avec if/elif géants
│   └── README.md                # Instructions d'analyse
│
├── 02-singleton/                # 🟡 Étape 1 : Configuration centralisée
│   └── README.md                # Instructions + squelette à compléter
│
├── 03-factory/                  # 🟡 Étape 2 : Création d'objets
│   └── README.md                # Instructions + squelette à compléter
│
├── 04-strategy-observer/        # 🟡 Étape 3 : Comportements
│   └── README.md                # Instructions + squelette à compléter
│
├── 05-state-command/            # 🟡 Étape 4 : États et actions
│   └── README.md                # Instructions + squelette à compléter
│
└── tests/                       # ✅ Tests de validation
    ├── test_01_legacy.py        # Vérifie que le legacy fonctionne
    ├── test_02_singleton.py     # Vérifie le Singleton
    ├── test_03_factory.py       # Vérifie la Factory
    ├── test_04_strategy.py      # Vérifie Strategy/Observer
    └── test_05_state.py         # Vérifie State/Command
```

> **Note** : Les solutions complètes sont disponibles dans un repository séparé (accès formateur uniquement).

## 🚀 Démarrage Rapide

### 1. Cloner le repository

```bash
git clone https://github.com/ECOLE-IT-2025/m1mode-design-patterns-lab.git
cd m1mode-design-patterns-lab
```

### 2. Installer les outils

```bash
# Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou: venv\Scripts\activate  # Windows

# Installer les dépendances
pip install pylint pytest
```

### 3. Analyser le code legacy

```bash
# Voir le score Pylint du code legacy
pylint 01-legacy/notification_legacy.py

# Générer le diagramme UML
pyreverse -o png -p Legacy 01-legacy/
```

### 4. Suivre les étapes de refactoring

Chaque dossier contient un `README.md` avec :
- Les instructions de l'étape
- Le pattern à implémenter
- Les critères de validation

## 📊 Métriques de Progression

| Étape | Score Pylint | Nb Classes | if/elif | Pattern |
|-------|-------------|------------|---------|---------|
| 01-legacy | ~3/10 | 1 | 8+ | ❌ Aucun |
| 02-singleton | ~5/10 | 2 | 8+ | Singleton |
| 03-factory | ~6/10 | 5 | 2-4 | Factory Method |
| 04-strategy | ~7/10 | 8 | 0-2 | Strategy + Observer |
| 05-state | ~8/10 | 12 | 0 | State + Command |

## 🧪 Exécuter les Tests

```bash
# Tous les tests
pytest tests/ -v

# Tests d'une étape spécifique
pytest tests/test_03_factory.py -v

# Avec couverture
pytest tests/ --cov=. --cov-report=html
```

## 📚 Ressources

- [Refactoring Guru - Design Patterns](https://refactoring.guru/design-patterns)
- [Python Patterns Guide](https://python-patterns.guide/)
- [Pylint Documentation](https://pylint.pycqa.org/)

## 🎓 Lien avec le Cours M1MODE

Ce lab correspond aux **Jours 3, 4 et 5** du cours M1MODE :
- **Jour 3** : Patterns Créationnels et Structurels (Singleton, Factory, Adapter, Decorator)
- **Jour 4** : Patterns Comportementaux (Observer, Strategy, State, Command)
- **Jour 5** : Intégration BPMN + Patterns

## 📝 License

MIT - École IT 2025
