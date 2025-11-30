# 🎯 FAQ - Questions Fréquemment Posées

## Installation et Configuration

### Q1: Comment installer le chatbot?

**Réponse courte:**
```bash
pip install -r requirements.txt
python main.py
```

**Pour plus de détails**, consultez `INSTALL_GUIDE.md`.

### Q2: Quel est la première chose à faire après avoir téléchargé?

**Réponse:**
```bash
# Option 1: Installation automatisée (recommandée pour débutants)
python quick_start.py

# Option 2: Installation manuelle
pip install -r requirements.txt
python main.py
```

### Q3: Quelle version de Python est requise?

**Réponse:** Python 3.7 ou plus récent.

**Vérifier votre version:**
```bash
python --version
```

### Q4: Puis-je utiliser Anaconda à la place de pip?

**Réponse:** Oui!
```bash
conda create -n chatbot python=3.9
conda activate chatbot
pip install -r requirements.txt
python main.py
```

### Q5: L'installation est très lente, c'est normal?

**Réponse:** Oui! À la première utilisation:
- PyTorch se télécharge (~2 GB)
- Le modèle d'embeddings se télécharge (~500 MB)
- Cela ne prend que quelques minutes

Les utilisations suivantes seront instantanées.

---

## Utilisation

### Q6: Comment démarrer le chatbot?

**Réponse:**
```bash
python main.py
```

### Q7: Quelles sont les commandes disponibles?

**Réponse:**
| Commande | Effet |
|----------|-------|
| `exit` / `quit` | Quitter le chatbot |
| `memory` | Voir l'historique de conversation |
| `clear` | Effacer la mémoire |
| `info` | Afficher les infos du bot |
| `debug` | Activer/désactiver le mode debug |

### Q8: Comment ajouter une nouvelle intention?

**Réponse:**
1. Ouvrir `knowledge_base.json`
2. Ajouter une nouvelle catégorie:
```json
"sports": [
  {
    "keywords": ["football", "tennis", "sport"],
    "responses": [
      "Les sports sont excellents!",
      "Quel sport préférez-vous?"
    ],
    "intent": "sports"
  }
]
```
3. Relancer le chatbot

### Q9: Comment améliorer les réponses?

**Réponse:** Modifiez `knowledge_base.json`:
- Ajoutez plus de `keywords`
- Modifiez ou ajoutez des `responses`
- Créez de nouvelles intentions

### Q10: Le chatbot ne me comprend pas, pourquoi?

**Réponses possibles:**
1. **Activez le debug mode** (tapez `debug`) pour voir comment le bot analyse votre question
2. **La confiance est trop basse** - Vérifiez les keywords
3. **L'intention est mauvaise** - Ajoutez plus d'exemples
4. **Reformulez votre question** - Essayez des variations

---

## Mode Debug

### Q11: Comment utiliser le mode debug?

**Réponse:**
```
👤 Vous: debug
🔍 Mode debug ACTIVÉ

👤 Vous: Bonjour!
🔍 === DEBUG: Détection d'intention ===
  keywords: greeting (confiance: 0.85)
  similarity: greeting (confiance: 0.88)
========================================
   📊 [Intent: greeting, Confiance: 0.88]
```

### Q12: Que montrent les résultats du debug?

**Réponse:**
- **keywords**: Résultat en analysant les mots-clés
- **similarity**: Résultat avec les embeddings
- **Confiance**: Score de certitude (0-1)

Plus proche de 1 = plus certain.

---

## Mémoire et Historique

### Q13: Combien de messages le chatbot garde-t-il en mémoire?

**Réponse:** Par défaut, 15 messages maximum.

**Pour changer:**
Modifiez dans `memory.py` ou créez le chatbot ainsi:
```python
bot = Chatbot()
bot.memory = ConversationMemory(max_size=30)  # 30 messages
```

### Q14: Comment accéder à l'historique?

**Réponse:**
```
👤 Vous: memory
📊 === Historique de la Conversation ===
1. 👤 USER: Bonjour!
2. 🤖 BOT: Bonjour! Je suis heureux...
...
```

Ou programmatiquement:
```python
from chatbot import Chatbot
bot = Chatbot()
history = bot.memory.get_history()
for msg in history:
    print(f"{msg['role']}: {msg['content']}")
```

### Q15: Comment effacer l'historique?

**Réponse:**
```
👤 Vous: clear
🧹 Mémoire de conversation effacée!
```

---

## Architecture et Modules

### Q16: Comment fonctionne le chatbot?

**Réponse courte:** En 5 étapes:
1. 📝 Normalise votre texte
2. 🎯 Détecte l'intention
3. 🔍 Cherche une réponse
4. 💾 Stocke en mémoire
5. 🤖 Affiche la réponse

**Pour plus de détails**, consultez `TECHNICAL_GUIDE.md`.

### Q17: Qu'est-ce que les "embeddings"?

**Réponse:** Les embeddings convertissent le texte en nombres (vecteurs):
```
"Bonjour" → [0.5, -0.3, 0.8, ..., 0.2]  (512 nombres)
"Salut" → [0.51, -0.29, 0.79, ..., 0.21]  (très proche!)

Similarité: 0.95 = Très ressemblant
```

### Q18: Quelle est la différence entre "keywords" et "embeddings"?

**Réponse:**
| Aspect | Keywords | Embeddings |
|--------|----------|-----------|
| Vitesse | ⚡ Rapide | 🐢 Lent |
| Précision | ⭐⭐☆ | ⭐⭐⭐ |
| Comprend variations | Non | Oui |
| Ressources | Léger | Lourd |

### Q19: Comment changer le modèle d'embeddings?

**Réponse:** Modifiez `config.py`:
```python
NLP_CONFIG = {
    'embedding_model': 'all-MiniLM-L6-v2'  # Plus rapide
}
```

Options: `distiluse-base-multilingual-v2`, `all-MiniLM-L6-v2`, `all-mpnet-base-v2`

### Q20: Puis-je désactiver les embeddings?

**Réponse:** Oui, commentez dans `nlp_utils.py`:
```python
# from sentence_transformers import SentenceTransformer
EMBEDDINGS_AVAILABLE = False
```

Le bot utilisera uniquement les mots-clés (plus rapide, moins précis).

---

## Extensions et Développement

### Q21: Comment créer une API REST?

**Réponse:** Avec Flask:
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
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
```

**Utilisation:**
```bash
pip install flask
python app.py
# Puis: curl -X POST http://localhost:5000/chat -d '{"message": "Bonjour"}'
```

### Q22: Comment créer une interface web?

**Réponse:** Utilisez Flask + HTML + JavaScript:
```html
<!-- index.html -->
<textarea id="input"></textarea>
<button onclick="sendMessage()">Envoyer</button>
<div id="response"></div>

<script>
function sendMessage() {
  fetch('/chat', {
    method: 'POST',
    body: JSON.stringify({message: document.getElementById('input').value})
  })
  .then(r => r.json())
  .then(data => {
    document.getElementById('response').innerText = data.response;
  });
}
</script>
```

### Q23: Comment sauvegarder les conversations dans une BD?

**Réponse:** Avec SQLite:
```python
import sqlite3

def save_conversations(bot):
    conn = sqlite3.connect('conversations.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS messages
                 (id INTEGER PRIMARY KEY, role TEXT, content TEXT, timestamp TEXT)''')
    
    for msg in bot.memory.get_history():
        c.execute('INSERT INTO messages (role, content, timestamp) VALUES (?, ?, ?)',
                  (msg['role'], msg['content'], msg['timestamp']))
    
    conn.commit()
```

### Q24: Comment faire apprendre le chatbot de nouvelles questions?

**Réponse:** Créez une fonction d'apprentissage:
```python
def learn(user_input, correct_intent):
    keywords = KeywordExtractor.extract_keywords(user_input)
    knowledge_base[correct_intent][0]['keywords'].extend(keywords)
    
    with open('knowledge_base.json', 'w', encoding='utf-8') as f:
        json.dump(knowledge_base, f, ensure_ascii=False)

# Utilisation
learn("Je veux jouer au foot", "sports")
```

### Q25: Puis-je utiliser GPT-3/GPT-4?

**Réponse:** Oui! Avec OpenAI API:
```python
import openai

def get_response_from_gpt(user_input):
    openai.api_key = "your-api-key"
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": user_input}]
    )
    return response.choices[0].message.content
```

---

## Dépannage et Erreurs

### Q26: "ModuleNotFoundError: No module named 'sentence_transformers'"

**Solution:**
```bash
pip install sentence-transformers
```

### Q27: "CUDA out of memory"

**Solution:** L'app utilise le CPU par défaut. Si vous avez une GPU faible:
```python
import os
os.environ['CUDA_VISIBLE_DEVICES'] = ''  # Forcer CPU
```

### Q28: "Permission denied" lors de l'installation

**Solution:**
```bash
# Windows (en tant qu'admin)
python -m pip install --user -r requirements.txt

# Linux/Mac
pip install --user -r requirements.txt
```

### Q29: Le chatbot crash sans message d'erreur

**Solutions:**
1. Activez le mode debug
2. Vérifiez knowledge_base.json est valide JSON
3. Vérifiez les encodages UTF-8

### Q30: Le chatbot est trop lent

**Solutions:**
1. Désactivez les embeddings
2. Utilisez un modèle plus léger
3. Réduisez la taille de la KB
4. Exécutez sur une machine plus puissante

---

## Questions Pédagogiques

### Q31: C'est quoi le NLP?

**Réponse:** NLP = Natural Language Processing (Traitement du Langage Naturel)

C'est la branche de l'IA qui permettaux machines de comprendre le langage humain.

### Q32: Comment les machines comprennent les mots?

**Réponse:** En les convertissant en nombres!
```
"chat" → [0.5, -0.3, 0.8, ...]  Vecteur de nombres
```

Les mots similaires ont des vecteurs similaires.

### Q33: Qu'est-ce qu'une "intention"?

**Réponse:** L'objectif ou le but derrière une question:
```
"Bonjour" → Intention: greeting (salutation)
"Aide-moi" → Intention: help (demande d'aide)
"C'est quoi l'IA?" → Intention: knowledge (question)
```

### Q34: Comment améliorer la précision du chatbot?

**Réponses:**
1. Ajoutez plus de keywords
2. Ajoutez plus de variations de réponses
3. Améliorez la base de connaissances
4. Activez les embeddings (meilleure précision)
5. Collectez du feedback utilisateur

### Q35: Quel langage ce chatbot utilise-t-il?

**Réponse:** Python! Un langage puissant et facile à apprendre, parfait pour l'IA et le machine learning.

---

## Ressources et Apprentissage

### Q36: Où trouver plus d'informations?

**Réponses:**
- 📖 README.md - Guide principal
- 📦 INSTALL_GUIDE.md - Installation
- 📚 TECHNICAL_GUIDE.md - Détails techniques
- 🎓 PROJECT_OVERVIEW.md - Vue d'ensemble
- 🚀 quick_start.py - Installation assistée
- 💡 examples.py - Exemples de code

### Q37: Où apprendre le NLP?

**Ressources:**
- Hugging Face: https://huggingface.co/
- SentenceTransformers: https://www.sbert.net/
- NLTK: https://www.nltk.org/
- Coursera: Cours NLP gratuits

### Q38: Puis-je utiliser ce code comme base pour mon projet?

**Réponse:** Absolutement! Le code est éducatif et libre d'utilisation.

### Q39: Comment contribuer à améliorer ce projet?

**Réponse:**
1. Ajoutez de nouvelles intentions
2. Améliorez les modèles NLP
3. Créez des extensions
4. Partagez vos améliorations

### Q40: C'est vraiment difficile?

**Réponse:** Non! Ce projet est conçu pour les débutants/intermédiaires.

**Points importants à comprendre:**
- Python basique (variables, boucles, fonctions)
- JSON (format de données)
- Concept simple d'IA (matching de patterns)

Rien de très avancé! 🚀

---

## Support Final

### Vous avez encore des questions?

1. **Consultez d'abord** la documentation (README, INSTALL_GUIDE, TECHNICAL_GUIDE)
2. **Activez le mode debug** pour voir ce qui se passe
3. **Lisez les commentaires** dans le code
4. **Testez les exemples** dans examples.py
5. **Recherchez sur Google** - c'est une bonne compétence!

### Bon apprentissage! 🎓

Ce projet est conçu pour vous enseigner:
- ✅ Architecture logicielle propre
- ✅ Traitement du langage naturel (NLP)
- ✅ Machine learning et embeddings
- ✅ Bonnes pratiques Python
- ✅ Développement d'applications réelles

**Continuez à apprendre et à pratiquer!**

---

*Dernière mise à jour: 2025*
