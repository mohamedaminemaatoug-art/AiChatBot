# AiChatBot
Beginner AI Chatbot - Python NLP Chatbot with Intent Detection, Embeddings, and Conversation Memory

# 🤖 Chatbot IA Avancé en Python

Un chatbot intelligent, bien structuré et modulaire, créé pour les étudiants développeurs avec une qualité professionnelle.

## 📋 Table des matières
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Architecture](#architecture)
- [Fonctionnalités](#fonctionnalités)
- [Guide détaillé](#guide-détaillé)
- [Améliorations futures](#améliorations-futures)

---

## 🚀 Installation

### Prérequis
- Python 3.7+
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner ou créer le projet** :
```bash
# Si vous avez un répertoire spécifique
cd AiChatBot
```

2. **Installer les dépendances** :
```bash
pip install sentence-transformers torch
```

Ou pour une installation plus rapide :
```bash
pip install sentence-transformers
```

> **Note**: La première exécution téléchargera un modèle d'embeddings (~500 MB) depuis Hugging Face. C'est normal et ne prend que quelques minutes.

---

## 💬 Utilisation

### Lancer le chatbot

```bash
python main.py
```

### Commandes disponibles

Une fois le chatbot lancé, vous pouvez:

| Commande | Description |
|----------|-------------|
| `exit` ou `quit` | Quitter le chatbot |
| `memory` | Afficher l'historique de la conversation |
| `clear` | Effacer la mémoire et recommencer |
| `info` | Afficher les informations du bot |
| `debug` | Activer/désactiver le mode debug |

### Exemple d'interaction

```
🤖 === BIENVENUE DANS LE CHATBOT IA ===
============================================================
Tapez 'exit' ou 'quit' pour quitter
Tapez 'memory' pour voir l'historique
...

👤 Vous: Bonjour!
🤖 Bot: Bonjour! Je suis heureux de vous aider. Comment puis-je vous assister?

👤 Vous: C'est quoi Python?
🤖 Bot: Python est un langage de programmation puissant et facile à apprendre...

👤 Vous: memory
📊 === Historique de la Conversation ===
1. 👤 USER: Bonjour!
2. 🤖 BOT: Bonjour! Je suis heureux de vous aider. Comment puis-je vous assister?
3. 👤 USER: C'est quoi Python?
4. 🤖 BOT: Python est un langage de programmation puissant et facile à apprendre...
```

---

## 🏗️ Architecture

Le projet est divisé en modules bien séparés pour faciliter la maintenance et l'extension:

```
AiChatBot/
│
├── main.py                  # Point d'entrée principal
│
├── chatbot.py              # Classe principale du chatbot
│                           # - Orchestre l'ensemble
│                           # - Gère les réponses
│                           # - Mode interactif
│
├── intent_manager.py       # Détection d'intentions
│                           # - Analyse les mots-clés
│                           # - Calcule la similarité
│                           # - Utilise le machine learning
│
├── nlp_utils.py            # Utilitaires NLP
│                           # - Normalisation du texte
│                           # - Embeddings (transformers)
│                           # - Extraction de mots-clés
│
├── memory.py               # Gestion de la mémoire
│                           # - Historique FIFO
│                           # - Contexte de conversation
│                           # - Stockage des timestamps
│
├── knowledge_base.json     # Base de connaissances
│                           # - Intentions et réponses
│                           # - Mots-clés
│                           # - Patterns
│
└── README.md               # Ce fichier
```

### Dépendances du projet

```
sentence-transformers    # Pour les embeddings (représentations vectorielles de texte)
torch                    # Backend de calcul pour les embeddings
numpy                    # Calculs numériques
```

---

## 🧠 Fonctionnalités

### 1. **Détection d'Intentions** 🎯
Le chatbot identifie ce que l'utilisateur veut vraiment dire:
- Mots-clés: Cherche des mots connus dans la question
- Similarité: Compare le texte avec des patterns connus
- Règles: Applique des logiques spécifiques

```python
# Exemple interne:
intention, confiance = chatbot.intent_manager.detect_intent("Bonjour!")
# Résultat: ("greeting", 0.95)
```

### 2. **Embeddings et Similarité Vectorielle** 📊
Utilise des représentations vectorielles pour comprendre le sens:
- Convertit le texte en vecteurs numériques
- Calcule la similarité cosinus entre vecteurs
- Trouve les réponses les plus pertinentes

### 3. **Base de Connaissances JSON** 📚
Facilement extensible et maintenable:
```json
{
  "greetings": [
    {
      "keywords": ["bonjour", "salut", "coucou"],
      "responses": [
        "Bonjour! Je suis heureux de vous aider."
      ],
      "intent": "greeting"
    }
  ]
}
```

### 4. **Mémoire de Conversation** 💾
Garde en mémoire les derniers messages:
- Stocke l'historique (max 15 messages par défaut)
- Préserve les timestamps
- Structure FIFO (First-In-First-Out)
- Peut être utilisée pour le contexte

### 5. **Mode Debug** 🔍
Idéal pour comprendre comment fonctionne le bot:
```
🔍 === DEBUG: Détection d'intention ===
  keywords: greeting (confiance: 0.85)
  similarity: greeting (confiance: 0.88)
========================================
```

### 6. **Fallback Intelligent** ⚙️
Si le bot ne comprend pas:
- Demande une reformulation
- Essaie plusieurs stratégies
- Retourne une réponse neutre si nécessaire

---

## 📖 Guide Détaillé

### Comment fonctionne le pipeline?

```
Entrée utilisateur
      ↓
Normalisation du texte (minuscules, accents)
      ↓
Extraction de mots-clés
      ↓
Détection d'intention:
  - Stratégie 1: Mots-clés (rapide)
  - Stratégie 2: Embeddings (précis)
  - Stratégie 3: Similarité simple (fallback)
      ↓
Récupération de réponse basée sur l'intention
      ↓
Stockage en mémoire
      ↓
Affichage de la réponse
```

### Exemple de code: Utilisation du chatbot

```python
from chatbot import Chatbot

# Initialiser
bot = Chatbot("knowledge_base.json")

# Traiter une entrée
response, metadata = bot.process_input("Bonjour!")

print(response)
# Output: "Bonjour! Je suis heureux de vous aider. Comment puis-je vous assister?"

print(metadata)
# Output: {
#     'intent': 'greeting',
#     'confidence': 0.95,
#     'memory_size': 1
# }

# Voir l'historique
bot.memory.print_history()

# Effacer la mémoire
bot.clear_memory()
```

### Ajouter une nouvelle intention

Pour ajouter une nouvelle intention à la base de connaissances:

1. **Ouvrir `knowledge_base.json`**
2. **Ajouter une nouvelle catégorie** :

```json
"science": [
  {
    "keywords": ["physique", "chimie", "biologie", "sciences"],
    "responses": [
      "La science est l'étude systématique du monde naturel!",
      "Quelle branche de la science vous intéresse?"
    ],
    "intent": "science"
  }
]
```

3. **Relancer le chatbot** - Les nouvelles intentions sont chargées automatiquement!

---

## 🎨 Code Clean et Structure

### Principes respectés

✅ **Modularité**: Chaque fichier a une responsabilité unique
✅ **Clarté**: Variables explicites et commentaires détaillés
✅ **Extensibilité**: Facile d'ajouter de nouvelles fonctionnalités
✅ **Pédagogie**: Commentaires en français, explications détaillées
✅ **Robustesse**: Gestion d'erreurs et fallbacks

### Style Python

- PEP 8 respecté (guide de style Python officiel)
- Docstrings pour toutes les fonctions
- Type hints pour la clarté
- Variables en snake_case

---

## 🚀 Améliorations Futures

### Court terme (facile à implémenter)

1. **Interface Web avec Flask** 🌐
```python
from flask import Flask, request, jsonify
from chatbot import Chatbot

app = Flask(__name__)
bot = Chatbot()

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json['message']
    response, metadata = bot.process_input(user_input)
    return jsonify({'response': response, 'metadata': metadata})

app.run(debug=True)
```

2. **Sauvegarde de la mémoire en base de données** 📦
```python
import sqlite3
def save_conversation_to_db(bot):
    conn = sqlite3.connect('conversations.db')
    for msg in bot.memory.get_history():
        # Sauvegarder dans la DB
```

3. **Amélioration de la base de connaissances** 📚
   - Ajouter plus d'intentions
   - Ajouter des catégories spécialisées
   - Créer un mode "apprentissage" pour apprendre des nouvelles questions

### Moyen terme (require plus de travail)

4. **API REST complet** 🔗
   - Endpoints pour ajouter/modifier des intentions
   - Système d'authentification
   - Rate limiting

5. **Interface UI modernes** 🎨
   - Dashboard React/Vue.js
   - Chat en temps réel
   - Analytics sur les conversations

6. **Intégration LLM** 🤖
   - Utiliser GPT-3/GPT-4 via OpenAI API
   - Améliorer les réponses avec le fine-tuning
   - Contexte plus intelligent

### Long terme (avancé)

7. **Multilingue** 🌍
   - Support de plusieurs langues
   - Traduction automatique
   - Modèles spécifiques par langue

8. **Apprentissage actif** 📈
   - Feedback utilisateur pour améliorer le modèle
   - Fine-tuning sur les données réelles
   - A/B testing des réponses

9. **Pipeline CI/CD** 🔄
   - Tests automatisés
   - Déploiement sur le cloud (AWS, GCP)
   - Monitoring et logs

10. **Agents multi-tâches** 🔗
    - Intégration avec d'autres outils
    - Exécution de tâches complexes
    - Conversations multi-turns avancées

---

## 📊 Complexité du Code

| Aspect | Niveau | Description |
|--------|--------|-------------|
| Installation | ⭐☆☆ | Très simple, pip install suffit |
| Compréhension | ⭐⭐☆ | Architecture claire, adaptée aux débutants |
| Extension | ⭐⭐☆ | Ajouter des intentions est facile |
| Maintenance | ⭐⭐☆ | Code bien organisé et documenté |
| Performance | ⭐⭐⭐ | Utilise des modèles optimisés |

---

## 🐛 Dépannage

### Problème: "ModuleNotFoundError: No module named 'sentence_transformers'"

**Solution:**
```bash
pip install sentence-transformers torch
```

### Problème: "Le premier lancement prend très longtemps"

**Explication**: Le modèle d'embeddings se télécharge (~500 MB). C'est normal.
**Solution**: Être patient, ça ne prend quelques minutes qu'une seule fois.

### Problème: "Le bot ne comprend pas ma question"

**Solution**: Essayez le mode debug (`debug`) pour voir comment le bot analyse votre question.

### Problème: "Erreur d'encodage UTF-8"

**Solution**: Vérifiez que votre fichier `knowledge_base.json` est en UTF-8.

---

## 📝 Licence

Ce projet est fourni à titre éducatif. Libre d'utilisation et de modification.

---

## 🤝 Contribution

Pour améliorer ce projet:
1. Ajoutez de nouvelles intentions à `knowledge_base.json`
2. Améliorez le code NLP
3. Proposez des améliorations

---

## 📞 Support

Des questions? Consultez:
- Les commentaires dans le code
- La documentation des modules
- Le mode debug du chatbot

---

**Bon codage! 🚀**
