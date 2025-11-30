# 🤝 Guide de Contribution

Merci de votre intérêt pour contribuer au Chatbot IA! 🎉

## Comment Contribuer

### 1. Issues (Signaler des bugs ou proposer des améliorations)

1. Allez sur la page [Issues](../../issues)
2. Cliquez sur "New Issue"
3. Décrivez clairement le problème ou l'idée
4. Incluez des exemples si possible

### 2. Pull Requests (Soumettre du code)

#### Avant de commencer:
1. **Fork** le projet
2. **Clone** votre fork:
   ```bash
   git clone https://github.com/votre-username/AiChatBot.git
   ```
3. **Créez une branche** pour votre feature:
   ```bash
   git checkout -b feature/ma-nouvelle-feature
   ```

#### Pendant le développement:
1. **Suivez le style PEP 8**
   ```bash
   pip install flake8
   flake8 .
   ```

2. **Ajoutez des commentaires** et des docstrings
3. **Testez votre code** avant de soumettre
4. **Commitez avec des messages clairs**:
   ```bash
   git add .
   git commit -m "Add: description de la feature"
   ```

#### Soumettre votre PR:
1. **Push** votre branche:
   ```bash
   git push origin feature/ma-nouvelle-feature
   ```
2. Créez une **Pull Request** sur GitHub
3. Décrivez les changements apportés
4. Attendez la review

## Types de Contributions Bienvenues

### 🐛 Bug Fixes
- Corriger les bugs existants
- Améliorer les performances
- Fixer les typos

### ✨ Nouvelles Fonctionnalités
- Ajouter de nouvelles intentions
- Améliorer la détection
- Ajouter de nouvelles stratégies NLP

### 📚 Documentation
- Améliorer les guides
- Ajouter des exemples
- Traduire en d'autres langues

### 🧪 Tests
- Ajouter des tests unitaires
- Améliorer la couverture de test
- Créer des tests d'intégration

## Standards de Code

### Python Style
```python
# ✅ BON
def process_user_input(text: str) -> str:
    """Process user input and return response."""
    normalized = TextNormalizer.normalize(text)
    return normalized

# ❌ MAUVAIS
def processUserInput(text):
    n = normalize(text)
    return n
```

### Commentaires
```python
# ✅ BON - Explique le POURQUOI
# Normaliser le texte pour améliorer la détection
normalized = TextNormalizer.normalize(text)

# ❌ MAUVAIS - Trop évident
normalized = text.lower()  # Convertir en minuscules
```

### Docstrings
```python
# ✅ BON
def detect_intent(self, text: str) -> Tuple[str, float]:
    """
    Détecte l'intention de l'utilisateur.
    
    Args:
        text (str): Texte d'entrée
        
    Returns:
        Tuple[str, float]: (intention, confiance)
    """
    pass

# ❌ MAUVAIS
def detect_intent(self, text):
    """Detect intent"""
    pass
```

## Processus de Review

1. **Automatisé** - Tests et checks passent automatiquement
2. **Manual** - Au moins 1 review par un mainteneur
3. **Feedback** - Discussions sur les changements
4. **Merge** - Une fois approuvé

## Idées de Contributions

Si vous ne savez pas par où commencer:

### Facile
- [ ] Ajouter 5 nouvelles intentions à `knowledge_base.json`
- [ ] Améliorer les commentaires d'une fonction
- [ ] Corriger les typos dans la documentation
- [ ] Ajouter des exemples dans `examples.py`

### Intermédiaire
- [ ] Créer une API REST avec Flask
- [ ] Ajouter des tests unitaires
- [ ] Implémenter le support multilingue
- [ ] Créer une interface web simple

### Avancé
- [ ] Intégrer GPT-3/GPT-4
- [ ] Fine-tuner le modèle ML
- [ ] Créer un pipeline CI/CD
- [ ] Déployer sur le cloud

## Questions?

- 📧 Email: [votre-email]
- 💬 Discussions: [Page des discussions GitHub]
- 📚 Documentation: Voir README.md

## Remerciements

Merci pour votre contribution! 🙏

---

**Code of Conduct**: Soyez respectueux et constructif dans vos interactions.
