# 📖 GUIDE TECHNIQUE - Explication Détaillée du Code

## Table des matières
1. [Architecture globale](#architecture-globale)
2. [Pipeline de traitement](#pipeline-de-traitement)
3. [Explication de chaque module](#explication-de-chaque-module)
4. [Concepts NLP](#concepts-nlp)
5. [Extensions possibles](#extensions-possibles)

---

## 🏗️ Architecture Globale

### Diagramme de flux

```
┌─────────────────────────────────────────────────────────────┐
│                   UTILISATEUR (Console)                     │
└──────────────────────────┬──────────────────────────────────┘
                           │ Entrée texte
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                 MAIN.PY (Point d'entrée)                    │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                CHATBOT.PY (Orchestrateur)                   │
│  - Traite l'entrée utilisateur                              │
│  - Appelle les modules appropriés                           │
│  - Retourne une réponse                                     │
└─────────────────────────────────────────────────────────────┘
         │                        │                      │
         ▼                        ▼                      ▼
    ┌─────────────┐          ┌──────────────┐      ┌──────────┐
    │ NLP_UTILS.PY│          │INT_MANAGER.PY│      │MEMORY.PY │
    │             │          │              │      │          │
    │ Normalise   │          │ Détecte      │      │ Conserve │
    │ le texte    │          │ l'intention  │      │ histor.  │
    └─────────────┘          └──────────────┘      └──────────┘
                                    │
                                    ▼
                        ┌──────────────────────┐
                        │KNOWLEDGE_BASE.JSON   │
                        │  - Intentions        │
                        │  - Mots-clés         │
                        │  - Réponses          │
                        └──────────────────────┘
                                    │
                           Sélection réponse
                                    │
                                    ▼
                        ┌──────────────────────┐
                        │    Réponse finale    │
                        └──────────────────────┘
```

### Modèle MVC

Le projet suit le pattern **MVC (Model-View-Controller)**:

- **Model** (`nlp_utils.py`, `knowledge_base.json`): Données et logique NLP
- **View** (`main.py`, interface console): Affichage
- **Controller** (`chatbot.py`, `intent_manager.py`): Logique métier

---

## 🔄 Pipeline de Traitement

### Étape 1: Réception et normalisation

```python
# Entrée utilisateur
user_input = "Salut! C'est quoi l'IA?"

# Normalisation (nlp_utils.py)
normalized = TextNormalizer.normalize(user_input)
# Résultat: "salut c'est quoi l'ia"
```

**Ce qui se passe:**
- Conversion en minuscules
- Suppression des accents
- Suppression de la ponctuation

### Étape 2: Extraction de mots-clés

```python
# Extraction de mots-clés
keywords = KeywordExtractor.extract_keywords(normalized)
# Résultat: ['salut', 'quoi', 'ia']
```

**Processus:**
- Découper le texte en mots
- Supprimer les mots vides (stopwords)
- Garder les N meilleurs mots

### Étape 3: Détection d'intention

Le système utilise **3 stratégies** dans cet ordre:

#### Stratégie 1: Mots-clés (rapide)
```python
# Chercher si les mots-clés du texte correspondent
# à ceux de la base de connaissances
if "salut" in greetings_keywords:  # Trouvé!
    intention = "greeting"
    confidence = 0.95
```

**Avantage**: Très rapide, précis pour les patterns simples
**Inconvénient**: Ne comprend pas les variations

#### Stratégie 2: Embeddings (lent mais très précis)
```python
# Convertir le texte en vecteur
text_embedding = model.encode("Salut! C'est quoi l'IA?")
# Résultat: array([0.123, -0.456, 0.789, ...])  # 512 dimensions

# Comparer avec les vecteurs des réponses connues
similarity = cosine_similarity(text_embedding, known_response_embeddings)
# Résultat: 0.87

if similarity > 0.5:
    intention = "greeting"
    confidence = 0.87
```

**Avantage**: Comprend le sens même avec variations
**Inconvénient**: Plus lent, nécessite un modèle ML

#### Stratégie 3: Similarité simple (fallback)
```python
# Si les embeddings ne sont pas disponibles
# Comparer les ensembles de mots-clés

keywords_user = {"salut", "quoi", "ia"}
keywords_response = {"salut", "aide", "quoi"}

jaccard_similarity = len(intersection) / len(union)
# Résultat: 0.6
```

**Avantage**: Toujours disponible, aucune dépendance
**Inconvénient**: Moins précis

### Étape 4: Récupération de la réponse

```python
# Une fois l'intention détectée
intention = "greeting"

# Chercher dans la base de connaissances
responses = knowledge_base["greeting"][0]["responses"]
# Résultat: [
#   "Bonjour! Je suis heureux de vous aider.",
#   "Salut! Qu'est-ce que je peux faire pour vous?"
# ]

# Sélectionner une réponse aléatoire
response = random.choice(responses)
# Résultat: "Bonjour! Je suis heureux de vous aider."
```

### Étape 5: Stockage en mémoire

```python
# Ajouter à l'historique
memory.add_message('user', user_input)
memory.add_message('bot', response, confidence)

# Résultat en mémoire:
[
  {'role': 'user', 'content': 'Salut!', 'timestamp': '...', 'confidence': 0.0},
  {'role': 'bot', 'content': 'Bonjour!', 'timestamp': '...', 'confidence': 0.95}
]
```

### Étape 6: Affichage

```python
print(f"🤖 Bot: {response}")
print(f"   [Intent: {intent}, Confiance: {confidence:.2f}]")
```

---

## 📚 Explication de Chaque Module

### 1️⃣ nlp_utils.py - Traitement du Langage

#### TextNormalizer
**Responsabilité**: Nettoyer et normaliser le texte

```python
class TextNormalizer:
    # Convertir "Çà Va? J'AIME!" en "ca va j'aime"
    normalize("Çà Va? J'AIME!")  # → "ca va j'aime"
    
    # Retirer ponctuation
    remove_punctuation("Bonjour!")  # → "Bonjour"
    
    # Découper en mots
    tokenize("Bonjour monde")  # → ["Bonjour", "monde"]
```

**Pourquoi c'est important:**
- "Bonjour" et "bonjour" ne doivent pas être distincts
- "café" et "cafe" doivent être comparés identiquement
- Les mots doivent être séparés pour l'analyse

#### SimilarityCalculator
**Responsabilité**: Calculer la ressemblance entre textes

```python
class SimilarityCalculator:
    # Convertir texte en nombre (embedding)
    embedding = model.encode("Bonjour!")  # 512 nombres
    
    # Comparer deux textes
    sim = calc.compute_similarity("Bonjour", "Salut")
    # → 0.87 (très similaire)
    
    # Trouver les textes les plus similaires
    results = calc.find_most_similar(
        "Bonjour",
        ["Salut", "Au revoir", "Comment ça va"],
        top_k=1
    )
    # → [("Salut", 0.87)]
```

**Comment fonctionnent les embeddings:**

```
Texte: "Le chat est sur le tapis"
              ↓ (sentence-transformers)
Vecteur: [0.12, -0.45, 0.89, 0.23, ..., -0.67]
         (512 dimensions)

Texte: "Le chaton est sur la table"
              ↓
Vecteur: [0.11, -0.46, 0.88, 0.22, ..., -0.68]
         (Très proche du premier!)

Similarité cosinus = 0.95
(Les vecteurs pointent dans la même direction)
```

#### KeywordExtractor
**Responsabilité**: Extraire les mots importants

```python
class KeywordExtractor:
    # Extraire les mots significatifs
    keywords = extract_keywords(
        "Je veux apprendre Python et l'IA",
        top_k=5
    )
    # → ["veux", "apprendre", "python", "ia"]
    # (les mots vides comme "je", "et" sont supprimés)
    
    # Trouver les mots-clés connus dans un texte
    matches = match_keywords(
        "Je veux apprendre Python",
        ["python", "java", "javascript"]
    )
    # → {"python"}
```

**Mots vides (stopwords) en français:**
- Articles: le, la, les, un, une, des
- Prépositions: de, à, en, dans, sur, par
- Pronoms: je, tu, il, elle, nous, vous, ils, elles
- Verbes courants: est, sont, avoir, être

---

### 2️⃣ intent_manager.py - Détection d'Intentions

#### IntentManager
**Responsabilité**: Identifier ce que l'utilisateur veut vraiment

```python
class IntentManager:
    # Détecter l'intention avec toutes les stratégies
    intent, confidence = detect_intent("Bonjour!")
    # → ("greeting", 0.95)
    
    # Détecter par mots-clés uniquement
    result = detect_by_keywords("Bonjour")
    # → ("greeting", 1.0)
    
    # Détecter par similarité d'embeddings
    result = detect_by_similarity("Salut les amis!", threshold=0.5)
    # → ("greeting", 0.88)
```

**Processus de détection complet:**

```python
def detect_intent(text):
    # 1. Stratégie 1: Mots-clés
    result1 = detect_by_keywords(text)
    
    # 2. Stratégie 2: Embeddings
    result2 = detect_by_similarity(text)
    
    # 3. Stratégie 3: Fallback
    result3 = detect_by_simple_similarity(text)
    
    # 4. Prendre le meilleur résultat
    if result1:
        return result1
    elif result2:
        return result2
    elif result3:
        return result3
    else:
        return ("unknown", 0.0)
```

---

### 3️⃣ memory.py - Gestion de l'Historique

#### ConversationMemory
**Responsabilité**: Garder en mémoire la conversation

```python
class ConversationMemory:
    # Ajouter un message
    memory.add_message('user', "Bonjour!")
    memory.add_message('bot', "Salut!", confidence=0.95)
    
    # Récupérer l'historique
    history = memory.get_history()
    # → [
    #     {'role': 'user', 'content': '...', ...},
    #     {'role': 'bot', 'content': '...', ...}
    #   ]
    
    # Récupérer les N derniers messages
    recent = memory.get_last_n_messages(5)
    
    # Générer un contexte texte
    context = memory.get_context()
    # "Historique récent:\n- Utilisateur: ..."
    
    # Effacer tout
    memory.clear()
```

**Structure FIFO (File d'attente):**

```
Nouveau message
      ↓
[Message1, Message2, Message3, Message4, Message5]
               ↑
        Max 15 messages (par défaut)
               
Si on ajoute un 16ème message:
[Message2, Message3, Message4, Message5, Message16]
 (Message1 est supprimé automatiquement)
```

---

### 4️⃣ chatbot.py - Orchestrateur Principal

#### Classe Chatbot
**Responsabilité**: Coordonner tous les modules

```python
class Chatbot:
    def __init__(self, kb_path):
        # Charger la base de connaissances
        self.knowledge_base = load_json(kb_path)
        
        # Initialiser les composants
        self.intent_manager = IntentManager(kb)
        self.memory = ConversationMemory()
    
    def process_input(self, user_input):
        # 1. Ajouter à la mémoire
        self.memory.add_message('user', user_input)
        
        # 2. Détecter l'intention
        intent, confidence = self.intent_manager.detect_intent(user_input)
        
        # 3. Récupérer une réponse
        response = self._get_response(intent)
        
        # 4. Ajouter à la mémoire
        self.memory.add_message('bot', response, confidence)
        
        # 5. Retourner
        return response, {'intent': intent, 'confidence': confidence}
```

**Flux complet d'une question:**

```
Input: "Bonjour!"
    ↓
1. Normalisation: "bonjour"
    ↓
2. Extraction mots-clés: ["bonjour"]
    ↓
3. Détection intention: "greeting" (confiance 0.95)
    ↓
4. Recherche dans KB: {"greeting": {...}}
    ↓
5. Sélection réponse: "Bonjour! Comment allez-vous?"
    ↓
6. Stockage mémoire: {user, bot}
    ↓
Output: "Bonjour! Comment allez-vous?"
```

---

### 5️⃣ knowledge_base.json - Base de Connaissances

**Structure JSON:**

```json
{
  "greetings": [
    {
      "keywords": ["bonjour", "salut", "coucou"],
      "responses": [
        "Bonjour! Je suis heureux de vous aider.",
        "Salut! Qu'est-ce que je peux faire?"
      ],
      "intent": "greeting"
    }
  ]
}
```

**Explication:**
- `greetings`: Catégorie d'intention
  - `keywords`: Mots-clés pour la détection
  - `responses`: Réponses possibles (choisie aléatoirement)
  - `intent`: Nom de l'intention

---

## 🧠 Concepts NLP Expliqués

### Embeddings (Plongements)

**Concept simple:**
- Un texte est converti en nombres (vecteur)
- Les textes similaires ont des vecteurs similaires

```
"chat" → [0.5, 0.3, -0.2, 0.8, ...]
"chien" → [0.51, 0.29, -0.21, 0.79, ...]  (proche du chat!)
"voiture" → [0.1, 0.9, 0.5, 0.2, ...]  (très différent)
```

**Utilité:**
- Mesurer la ressemblance entre deux phrases
- Trouver des synonymes
- Comprendre le contexte

### Similarité Cosinus

**Concept:**
- Compare la direction de deux vecteurs
- Résultat entre 0 et 1

```
Vecteur 1: [1, 0] → Direction: Est →
Vecteur 2: [1, 1] → Direction: Nord-Est ↗
Angle entre eux: 45° → Similarité: cos(45°) ≈ 0.7

Vecteur 3: [1, 0] → Direction: Est →
Vecteur 4: [-1, 0] → Direction: Ouest ←
Angle entre eux: 180° → Similarité: cos(180°) = -1
```

### Stopwords

**Concept:**
- Mots très communs qui n'ont pas beaucoup de sens
- On les supprime pour améliorer la précision

```
Texte original: "Je suis heureux de vous aider"
Stopwords: {je, suis, de, vous}
Après suppression: "heureux aider"
```

---

## 🚀 Extensions Possibles

### Extension 1: API Flask

```python
# app.py
from flask import Flask, request, jsonify
from chatbot import Chatbot

app = Flask(__name__)
bot = Chatbot()

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json['message']
    response, metadata = bot.process_input(user_input)
    return jsonify({
        'response': response,
        'metadata': metadata
    })

if __name__ == '__main__':
    app.run(debug=True)

# Utilisation:
# curl -X POST http://localhost:5000/chat -d '{"message": "Bonjour"}'
```

### Extension 2: Interface Web

```html
<!-- index.html -->
<div id="chatbox">
  <div id="messages"></div>
  <input id="input" type="text" placeholder="Tapez votre message...">
  <button onclick="sendMessage()">Envoyer</button>
</div>

<script>
function sendMessage() {
  const message = document.getElementById('input').value;
  fetch('/chat', {
    method: 'POST',
    body: JSON.stringify({message: message})
  })
  .then(r => r.json())
  .then(data => {
    displayMessage(data.response);
  });
}
</script>
```

### Extension 3: Persistance Base de Données

```python
# Sauvegarder les conversations
import sqlite3

def save_to_db(bot):
    conn = sqlite3.connect('conversations.db')
    c = conn.cursor()
    
    for msg in bot.memory.get_history():
        c.execute('''
            INSERT INTO messages (role, content, timestamp)
            VALUES (?, ?, ?)
        ''', (msg['role'], msg['content'], msg['timestamp']))
    
    conn.commit()
```

### Extension 4: Apprentissage Actif

```python
# Apprendre de nouvelles questions
def learn_pattern(user_input, correct_intent):
    """Ajouter un nouveau pattern à la KB"""
    keywords = KeywordExtractor.extract_keywords(user_input)
    
    # Ajouter à la base de connaissances
    knowledge_base[correct_intent][0]['keywords'].extend(keywords)
    
    # Sauvegarder
    with open('knowledge_base.json', 'w') as f:
        json.dump(knowledge_base, f)
```

---

**Fin du guide technique!** 🎉
