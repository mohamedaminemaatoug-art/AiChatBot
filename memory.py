"""
🧠 memory.py - Gestion de la mémoire courte du chatbot
=====================================================

Ce module implémente une mémoire FIFO (First-In-First-Out) limitée
pour conserver l'historique de la conversation.

À mesure que de nouveaux messages arrivent, les plus anciens sont supprimés
pour éviter que la mémoire ne prenne trop d'espace.
"""

from collections import deque
from typing import List, Dict
from datetime import datetime


class ConversationMemory:
    """
    Classe pour gérer la mémoire courte de la conversation.
    
    Elle stocke les interactions utilisateur-bot avec un timestamp
    et limite le nombre de messages stockés pour éviter les fuites mémoire.
    """
    
    def __init__(self, max_size: int = 10):
        """
        Initialise la mémoire de conversation.
        
        Args:
            max_size (int): Nombre maximum de messages à stocker (défaut: 10)
        """
        self.max_size = max_size
        # deque est une structure de données optimisée pour FIFO
        self.history: deque = deque(maxlen=max_size)
    
    def add_message(self, role: str, content: str, confidence: float = 0.0):
        """
        Ajoute un message à l'historique.
        
        Args:
            role (str): 'user' ou 'bot'
            content (str): Le texte du message
            confidence (float): Score de confiance (pour les réponses du bot)
        """
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat(),
            'confidence': confidence
        }
        self.history.append(message)
    
    def get_history(self) -> List[Dict]:
        """
        Retourne tout l'historique de la conversation.
        
        Returns:
            List[Dict]: Liste des messages avec leurs métadonnées
        """
        return list(self.history)
    
    def get_last_n_messages(self, n: int = 5) -> List[Dict]:
        """
        Retourne les N derniers messages.
        
        Args:
            n (int): Nombre de messages à retourner
            
        Returns:
            List[Dict]: Les N derniers messages
        """
        return list(self.history)[-n:] if len(self.history) > 0 else []
    
    def get_context(self) -> str:
        """
        Génère un contexte texte à partir des derniers messages.
        Utile pour envoyer à une IA pour tenir compte du contexte.
        
        Returns:
            str: Contexte formaté
        """
        if not self.history:
            return "Pas d'historique"
        
        context = "Historique récent de la conversation:\n"
        for msg in self.get_last_n_messages(5):
            role = "Utilisateur" if msg['role'] == 'user' else "Bot"
            context += f"- {role}: {msg['content']}\n"
        
        return context
    
    def clear(self):
        """Efface complètement l'historique."""
        self.history.clear()
    
    def get_size(self) -> int:
        """
        Retourne le nombre de messages stockés.
        
        Returns:
            int: Nombre de messages dans la mémoire
        """
        return len(self.history)
    
    def print_history(self):
        """Affiche l'historique de manière lisible."""
        if not self.history:
            print("📝 L'historique est vide.")
            return
        
        print("\n📊 === Historique de la Conversation ===")
        for idx, msg in enumerate(self.history, 1):
            role_emoji = "👤" if msg['role'] == 'user' else "🤖"
            confidence_str = f" (confiance: {msg['confidence']:.2f})" if msg['confidence'] > 0 else ""
            print(f"{idx}. {role_emoji} {msg['role'].upper()}: {msg['content']}{confidence_str}")
        print("=" * 40 + "\n")
