## 📦 GUIDE D'INSTALLATION COMPLET

### 🚀 Installation Rapide (3 minutes)

#### Étape 1: Vérifier Python
```bash
python --version
# Vous devez avoir Python 3.7 ou plus récent
```

#### Étape 2: Installer les dépendances
```bash
pip install -r requirements.txt
```

Ou manuellement:
```bash
pip install sentence-transformers torch
```

#### Étape 3: Lancer le chatbot
```bash
python main.py
```

---

### 🔧 Installation Assistée (recommandé)

Si vous êtes débutant, utilisez le script d'installation automatisée:

```bash
python setup.py
```

Ce script va:
- ✅ Vérifier que tous les fichiers sont présents
- ✅ Vérifier votre version de Python
- ✅ Installer automatiquement les dépendances
- ✅ Tester que tout fonctionne
- ✅ Lancer un test du chatbot

---

### 🖥️ Installation Détaillée Pas-à-Pas

#### 1. Cloner/Télécharger le projet
```bash
# Si vous avez git
git clone https://github.com/votre_username/AiChatBot.git
cd AiChatBot

# Ou manuellement: télécharger et extraire les fichiers
cd AiChatBot
```

#### 2. Créer un environnement virtuel (RECOMMANDÉ)
```bash
# Windows:
python -m venv venv
venv\Scripts\activate

# Linux/Mac:
python3 -m venv venv
source venv/bin/activate
```

#### 3. Mettre à jour pip
```bash
python -m pip install --upgrade pip
```

#### 4. Installer les dépendances
```bash
# Méthode 1: Avec requirements.txt (recommandé)
pip install -r requirements.txt

# Méthode 2: Installation manuelle
pip install sentence-transformers torch numpy scipy
```

#### 5. Vérifier l'installation
```bash
# Tester l'import des modules
python -c "import sentence_transformers; print('✅ OK')"
python -c "import torch; print(f'✅ PyTorch {torch.__version__}')"
```

#### 6. Lancer le chatbot
```bash
python main.py
```

---

### ⏬ Téléchargement des modèles

À la **première utilisation**, sentence-transformers téléchargera un modèle (~500 MB).

**C'est normal!** Cela ne prend que quelques minutes.

```
🔄 Chargement du modèle d'embeddings... (première utilisation peut prendre du temps)
✅ Modèle chargé!
```

---

### 🆘 Dépannage d'Installation

#### Problème: "ModuleNotFoundError: No module named 'sentence_transformers'"

**Cause**: Les dépendances ne sont pas installées.

**Solution**:
```bash
# Vérifier que vous êtes dans le bon répertoire
cd AiChatBot

# Réinstaller les dépendances
pip install -r requirements.txt

# Ou manuellement
pip install --upgrade sentence-transformers
```

#### Problème: "No module named 'torch'"

**Cause**: PyTorch n'est pas installé.

**Solution**:
```bash
pip install torch
# Cela peut prendre quelques minutes
```

#### Problème: "Permission denied" ou "Access denied"

**Cause**: Problème de permissions sur Windows/Linux.

**Solution Windows**:
```powershell
# Exécuter en tant qu'administrateur
python -m pip install --user -r requirements.txt
```

**Solution Linux/Mac**:
```bash
# Utiliser --user
pip install --user -r requirements.txt

# Ou utiliser un venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Problème: "SSL: CERTIFICATE_VERIFY_FAILED"

**Cause**: Problème de certificats SSL pour télécharger les paquets.

**Solution**:
```bash
# Contourner la vérification SSL (temporaire)
pip install --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
```

#### Problème: La première utilisation prend très longtemps

**Cause**: Le modèle d'embeddings se télécharge.

**Solution**: Être patient! C'est normal pour la première utilisation.

Pour suivre la progression:
```bash
# Windows
$env:SENTENCE_TRANSFORMERS_HOME="C:\tmp\sentence-transformers"
python main.py

# Linux/Mac
export SENTENCE_TRANSFORMERS_HOME=/tmp/sentence-transformers
python main.py
```

#### Problème: "CUDA out of memory" ou erreur GPU

**Cause**: Vous utilisez une GPU avec peu de mémoire.

**Solution**: Forcer l'utilisation du CPU:
```python
# Dans chatbot.py, avant d'initialiser:
import os
os.environ['CUDA_VISIBLE_DEVICES'] = ''  # Désactiver GPU
```

---

### 🐍 Installation avec Conda (Alternative)

Si vous utilisez Anaconda/Miniconda:

```bash
# Créer un environnement conda
conda create -n chatbot python=3.9
conda activate chatbot

# Installer les dépendances
conda install -c conda-forge sentence-transformers
conda install pytorch::pytorch -c pytorch

# Ou avec pip
pip install -r requirements.txt

# Lancer
python main.py
```

---

### 🚀 Vérifier que tout fonctionne

#### Test 1: Importer les modules
```bash
python -c "from chatbot import Chatbot; print('✅ Chatbot importé')"
python -c "from intent_manager import IntentManager; print('✅ IntentManager importé')"
python -c "from nlp_utils import SimilarityCalculator; print('✅ NLP utils importé')"
python -c "from memory import ConversationMemory; print('✅ Memory importé')"
```

#### Test 2: Lancer un test rapide
```bash
python examples.py
```

#### Test 3: Test interactif
```bash
python main.py

# Puis tapez:
# Bonjour!
# exit
```

---

### 📚 Configuration Avancée

#### Changer le modèle d'embeddings

Dans `config.py`:
```python
NLP_CONFIG = {
    'embedding_model': 'all-MiniLM-L6-v2',  # Plus rapide
    # Autres options:
    # 'distiluse-base-multilingual-v2'  # Recommandé
    # 'all-mpnet-base-v2'  # Plus lourd mais plus précis
}
```

#### Désactiver les embeddings (mode léger)

Si votre ordinateur est faible, vous pouvez désactiver les embeddings et utiliser la similarité simple:

Commentez la ligne dans `nlp_utils.py`:
```python
# try:
#     from sentence_transformers import SentenceTransformer, util
#     EMBEDDINGS_AVAILABLE = True
# except ImportError:
EMBEDDINGS_AVAILABLE = False  # Force la désactivation
```

---

### 📊 Configuration système recommandée

| Composant | Minimum | Recommandé |
|-----------|---------|-----------|
| RAM | 4 GB | 8 GB+ |
| CPU | Dual-core | Quad-core+ |
| Disque | 1 GB libre | 2 GB libre |
| Connexion | Pour télécharger les modèles | 10 Mbps+ |
| Python | 3.7 | 3.9+ |

---

### ✅ Checklist d'Installation

- [ ] Python 3.7+ installé
- [ ] Dépendances installées: `pip install -r requirements.txt`
- [ ] Tous les fichiers du projet présents
- [ ] Tests d'import réussis
- [ ] Première exécution réussie: `python main.py`
- [ ] Chatbot répond aux questions
- [ ] Mode debug fonctionne: tapez `debug`
- [ ] Historique fonctionne: tapez `memory`

---

### 🎉 Prêt!

Vous êtes maintenant prêt à utiliser le chatbot! 🚀

```bash
python main.py
```

Bon codage! 💻
