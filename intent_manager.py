"""
🎯 intent_manager.py - Gestionnaire des Intentions
================================================

Ce module identifie l'intention de l'utilisateur en analysant:
1. Les mots-clés présents
2. La similarité du texte avec les patterns connus
3. Les règles définies

L'intention est le sujet/objectif de la question de l'utilisateur.
Par exemple: "bonjour" -> intention "greeting"
"""

from typing import Dict, List, Tuple, Optional
from nlp_utils import TextNormalizer, KeywordExtractor, SimilarityCalculator, EMBEDDINGS_AVAILABLE, simple_similarity


class IntentManager:
    """
    Classe pour gérer la détection d'intentions.
    Utilise plusieurs stratégies: mots-clés, similarité, règles.
    """
    
    def __init__(self, knowledge_base: Dict):
        """
        Initialise le gestionnaire d'intentions.
        
        Args:
            knowledge_base (Dict): Base de connaissances avec les intentions
        """
        self.knowledge_base = knowledge_base
        self.similarity_calculator = None
        
        # Initialiser le calculateur de similarité si disponible
        if EMBEDDINGS_AVAILABLE:
            try:
                self.similarity_calculator = SimilarityCalculator()
            except Exception as e:
                print(f"⚠️  Erreur lors du chargement du modèle d'embeddings: {e}")
                print("   Les mots-clés et règles simples seront utilisés uniquement.")
        else:
            print("ℹ️  Utilisation du mode fallback (similarité simple par mots-clés)")
    
    def get_all_intents(self) -> List[str]:
        """
        Retourne la liste de toutes les intentions disponibles.
        
        Returns:
            List[str]: Liste des noms d'intentions
        """
        return list(self.knowledge_base.keys())
    
    def extract_keywords_from_text(self, text: str) -> List[str]:
        """
        Extrait les mots-clés d'un texte utilisateur.
        
        Args:
            text (str): Texte d'entrée
            
        Returns:
            List[str]: Liste des mots-clés trouvés
        """
        return KeywordExtractor.extract_keywords(text, top_k=10)
    
    def detect_by_keywords(self, text: str) -> Optional[Tuple[str, float]]:
        """
        Détecte l'intention en cherchant des mots-clés connus.
        
        Args:
            text (str): Texte d'entrée
            
        Returns:
            Optional[Tuple[str, float]]: (intention, confiance) ou None
        """
        text_normalized = TextNormalizer.normalize(text)
        best_match = None
        best_score = 0.0
        
        # Parcourir chaque catégorie d'intention
        for intent_name, intent_data in self.knowledge_base.items():
            # Parcourir chaque item dans la catégorie
            for item in intent_data:
                keywords = item.get('keywords', [])
                
                # Si pas de keywords, skip (cas du default)
                if not keywords:
                    continue
                
                # Compter combien de mots-clés correspondent
                matches = KeywordExtractor.match_keywords(text_normalized, keywords)
                
                if matches:
                    # Score basé sur le nombre de correspondances
                    score = len(matches) / max(len(keywords), 1)
                    
                    # Garder le meilleur score
                    if score > best_score:
                        best_score = score
                        detected_intent = item.get('intent', intent_name)
                        best_match = (detected_intent, score)
        
        return best_match if best_score > 0 else None
    
    def detect_by_similarity(self, text: str, threshold: float = 0.5) -> Optional[Tuple[str, float]]:
        """
        Détecte l'intention en utilisant la similarité de texte.
        Nécessite sentence-transformers.
        
        Args:
            text (str): Texte d'entrée
            threshold (float): Seuil minimum de similarité (0-1)
            
        Returns:
            Optional[Tuple[str, float]]: (intention, confiance) ou None
        """
        if not self.similarity_calculator:
            return None
        
        best_match = None
        best_score = 0.0
        
        # Parcourir les patterns de réponses
        for intent_name, intent_data in self.knowledge_base.items():
            for item in intent_data:
                # Prendre les réponses comme patterns de comparaison
                responses = item.get('responses', [])
                
                for response in responses:
                    try:
                        similarity = self.similarity_calculator.compute_similarity(text, response)
                        
                        if similarity > best_score:
                            best_score = similarity
                            best_match = (item.get('intent', intent_name), similarity)
                    except Exception as e:
                        print(f"⚠️  Erreur dans le calcul de similarité: {e}")
        
        return best_match if best_score > threshold else None
    
    def detect_by_simple_similarity(self, text: str) -> Optional[Tuple[str, float]]:
        """
        Détecte l'intention avec la similarité simple (Jaccard).
        Fallback si embeddings indisponibles.
        
        Args:
            text (str): Texte d'entrée
            
        Returns:
            Optional[Tuple[str, float]]: (intention, confiance) ou None
        """
        best_match = None
        best_score = 0.0
        
        for intent_name, intent_data in self.knowledge_base.items():
            for item in intent_data:
                responses = item.get('responses', [])
                
                for response in responses:
                    similarity = simple_similarity(text, response)
                    
                    if similarity > best_score:
                        best_score = similarity
                        best_match = (item.get('intent', intent_name), similarity)
        
        return best_match if best_score > 0.1 else None
    
    def detect_intent(self, text: str, debug: bool = False) -> Tuple[str, float]:
        """
        Détecte l'intention en utilisant plusieurs stratégies.
        
        Stratégies utilisées (dans cet ordre):
        1. Détection par mots-clés (rapide, précis)
        2. Détection par similarité d'embeddings (lent, très précis)
        3. Détection par similarité simple (fallback)
        
        Args:
            text (str): Texte d'entrée
            debug (bool): Afficher les détails du processus
            
        Returns:
            Tuple[str, float]: (intention détectée, score de confiance)
        """
        results = {
            'keywords': self.detect_by_keywords(text),
            'similarity': None,
            'simple_similarity': None
        }
        
        # Essayer la similarité d'embeddings si disponible
        if self.similarity_calculator:
            try:
                results['similarity'] = self.detect_by_similarity(text, threshold=0.3)
            except Exception as e:
                print(f"⚠️  Erreur dans detect_by_similarity: {e}")
        
        # Fallback: similarité simple
        if not results['similarity']:
            results['simple_similarity'] = self.detect_by_simple_similarity(text)
        
        # Afficher les résultats si debug
        if debug:
            print("\n🔍 === DEBUG: Détection d'intention ===")
            for strategy, result in results.items():
                if result:
                    print(f"  {strategy}: {result[0]} (confiance: {result[1]:.2f})")
            print("=" * 40)
        
        # Sélectionner le meilleur résultat
        # Priorité: keywords > similarity > simple_similarity > unknown
        best_result = results['keywords']
        
        if not best_result:
            best_result = results['similarity']
        
        if not best_result:
            best_result = results['simple_similarity']
        
        if not best_result:
            # Intent inconnu (fallback)
            best_result = ('unknown', 0.0)
        
        return best_result
    
    def get_intent_description(self, intent: str) -> str:
        """
        Retourne une description de l'intention.
        
        Args:
            intent (str): Nom de l'intention
            
        Returns:
            str: Description de l'intention
        """
        descriptions = {
            'greeting': 'L\'utilisateur salue le bot',
            'farewell': 'L\'utilisateur dit au revoir',
            'help': 'L\'utilisateur demande de l\'aide',
            'identity': 'L\'utilisateur demande qui est le bot',
            'knowledge': 'L\'utilisateur pose une question informative',
            'weather': 'L\'utilisateur pose une question sur la météo',
            'unknown': 'L\'intention est inconnue'
        }
        return descriptions.get(intent, 'Intention non catégorisée')
