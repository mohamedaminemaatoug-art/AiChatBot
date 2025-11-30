"""
🤖 chatbot.py - Chatbot IA Principal
===================================

Ce module contient la classe Chatbot qui orchestr tout:
- Gestion des intentions
- Recherche dans la base de connaissances
- Sélection des réponses
- Gestion de la mémoire
"""

import random
import json
from typing import Tuple, Optional
from intent_manager import IntentManager
from memory import ConversationMemory
from nlp_utils import TextNormalizer


class Chatbot:
    """
    Classe principale du chatbot IA.
    Orchestre le détection d'intentions et la génération de réponses.
    """
    
    def __init__(self, knowledge_base_path: str = "knowledge_base.json"):
        """
        Initialise le chatbot.
        
        Args:
            knowledge_base_path (str): Chemin vers le fichier JSON de la base de connaissances
        """
        # Charger la base de connaissances
        with open(knowledge_base_path, 'r', encoding='utf-8') as f:
            self.knowledge_base = json.load(f)
        
        # Initialiser les composants
        self.intent_manager = IntentManager(self.knowledge_base)
        self.memory = ConversationMemory(max_size=15)
        
        print("✅ Chatbot initialisé avec succès!")
        print(f"📚 Base de connaissances chargée: {len(self.knowledge_base)} catégories d'intentions")
    
    def process_input(self, user_input: str, debug: bool = False) -> Tuple[str, dict]:
        """
        Traite l'entrée utilisateur et retourne une réponse.
        
        Processus:
        1. Normaliser le texte
        2. Détecter l'intention
        3. Chercher la meilleure réponse
        4. Stocker dans la mémoire
        
        Args:
            user_input (str): Texte d'entrée de l'utilisateur
            debug (bool): Afficher les détails du processus
            
        Returns:
            Tuple[str, dict]: (réponse, métadonnées)
        """
        # Ajouter à la mémoire
        self.memory.add_message('user', user_input)
        
        # Normaliser
        normalized_input = TextNormalizer.normalize(user_input)
        
        # Détecter l'intention
        intent, confidence = self.intent_manager.detect_intent(normalized_input, debug=debug)
        
        if debug:
            print(f"🎯 Intention détectée: {intent} (confiance: {confidence:.2f})")
        
        # Récupérer une réponse basée sur l'intention
        response = self._get_response(intent, user_input)
        
        # Ajouter la réponse à la mémoire
        self.memory.add_message('bot', response, confidence)
        
        # Retourner la réponse avec les métadonnées
        metadata = {
            'intent': intent,
            'confidence': confidence,
            'memory_size': self.memory.get_size()
        }
        
        return response, metadata
    
    def _get_response(self, intent: str, user_input: str) -> str:
        """
        Sélectionne une réponse basée sur l'intention.
        
        Args:
            intent (str): L'intention détectée
            user_input (str): Le texte d'entrée (pour contexte)
            
        Returns:
            str: La réponse sélectionnée
        """
        # Chercher dans la base de connaissances
        # Chercher d'abord directement par clé d'intention
        responses = []
        
        # Parcourir toutes les catégories pour trouver l'intention
        for category_name, category_items in self.knowledge_base.items():
            for item in category_items:
                if item.get('intent') == intent:
                    item_responses = item.get('responses', [])
                    responses.extend(item_responses)
        
        # Si aucune réponse trouvée, chercher dans 'default'
        if not responses:
            default_category = self.knowledge_base.get('default', [])
            for item in default_category:
                item_responses = item.get('responses', [])
                responses.extend(item_responses)
        
        if responses:
            # Choisir aléatoirement pour plus de naturel
            return random.choice(responses)
        else:
            # Double fallback si aucune réponse trouvée
            return "Désolé, je ne sais pas comment répondre à ça. Pouvez-vous reformuler?"
    
    def get_memory(self):
        """Retourne l'objet mémoire."""
        return self.memory
    
    def clear_memory(self):
        """Efface la mémoire de conversation."""
        self.memory.clear()
        print("🧹 Mémoire de conversation effacée!")
    
    def get_conversation_context(self) -> str:
        """
        Retourne le contexte actuel de la conversation.
        Utile pour des analyses.
        
        Returns:
            str: Contexte formaté
        """
        return self.memory.get_context()
    
    def get_available_intents(self):
        """
        Retourne toutes les intentions disponibles.
        
        Returns:
            List[str]: Liste des intentions
        """
        return self.intent_manager.get_all_intents()
    
    def display_info(self):
        """Affiche les informations du chatbot."""
        print("\n" + "="*50)
        print("🤖 === INFORMATIONS DU CHATBOT ===")
        print("="*50)
        print(f"📚 Intentions disponibles: {', '.join(self.get_available_intents())}")
        print(f"💾 Mémoire actuelle: {self.memory.get_size()} messages")
        print(f"📊 Historique disponible: Oui")
        print("="*50 + "\n")


def interactive_mode():
    """
    Lance le chatbot en mode interactif dans la console.
    L'utilisateur peut converser directement.
    """
    print("\n" + "="*60)
    print("🤖 === BIENVENUE DANS LE CHATBOT IA ===")
    print("="*60)
    print("Tapez 'exit' ou 'quit' pour quitter")
    print("Tapez 'memory' pour voir l'historique")
    print("Tapez 'clear' pour effacer la mémoire")
    print("Tapez 'info' pour les informations du bot")
    print("Tapez 'debug' pour activer le mode debug")
    print("="*60 + "\n")
    
    # Initialiser le chatbot
    chatbot = Chatbot("knowledge_base.json")
    debug_mode = False
    
    while True:
        try:
            # Lire l'entrée utilisateur
            user_input = input("👤 Vous: ").strip()
            
            # Vérifier les commandes spéciales
            if user_input.lower() in ['exit', 'quit']:
                print("\n👋 Au revoir! Merci d'avoir utilisé le chatbot!")
                break
            
            elif user_input.lower() == 'memory':
                chatbot.memory.print_history()
                continue
            
            elif user_input.lower() == 'clear':
                chatbot.clear_memory()
                continue
            
            elif user_input.lower() == 'info':
                chatbot.display_info()
                continue
            
            elif user_input.lower() == 'debug':
                debug_mode = not debug_mode
                status = "ACTIVÉ" if debug_mode else "DÉSACTIVÉ"
                print(f"🔍 Mode debug {status}\n")
                continue
            
            elif not user_input:
                continue
            
            # Traiter l'entrée normale
            response, metadata = chatbot.process_input(user_input, debug=debug_mode)
            print(f"\n🤖 Bot: {response}")
            
            if debug_mode:
                print(f"   📊 [Intent: {metadata['intent']}, Confiance: {metadata['confidence']:.2f}]\n")
            else:
                print()
        
        except KeyboardInterrupt:
            print("\n\n👋 Chatbot interrompu. Au revoir!")
            break
        
        except Exception as e:
            print(f"❌ Erreur: {e}")
            print("Veuillez reformuler votre question.\n")


if __name__ == "__main__":
    interactive_mode()
