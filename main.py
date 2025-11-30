"""
🚀 main.py - Point d'entrée du Chatbot IA
==========================================

Ce fichier démarre le chatbot en mode interactif.

🎯 INSTALLATION:
    pip install sentence-transformers torch

🚀 UTILISATION:
    python main.py

💡 Le chatbot vous permettra de:
   - Poser des questions
   - Avoir une conversation
   - Voir l'historique (tapez 'memory')
   - Activer le debug mode (tapez 'debug')
"""

# Importer le mode interactif du chatbot
from chatbot import interactive_mode

if __name__ == "__main__":
    # Lancer le chatbot en mode interactif
    interactive_mode()
