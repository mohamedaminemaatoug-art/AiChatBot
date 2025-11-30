"""
🧠 nlp_utils.py - Utilitaires de Traitement du Langage Naturel (NLP)
==================================================================

Ce module contient les fonctions essentielles du NLP:
- Normalisation du texte
- Calcul de similarité entre textes
- Extraction de mots-clés
- Utilisation de sentence-transformers pour les embeddings
"""

import re
import string
from typing import List, Tuple, Set
import numpy as np

# Tentative d'importer sentence-transformers (la dépendance clé)
try:
    from sentence_transformers import SentenceTransformer, util
    EMBEDDINGS_AVAILABLE = True
except ImportError:
    EMBEDDINGS_AVAILABLE = False
    print("⚠️  sentence-transformers n'est pas installé. Installer: pip install sentence-transformers")


class TextNormalizer:
    """
    Classe pour normaliser et nettoyer le texte.
    Utile pour préparer le texte avant l'analyse.
    """
    
    @staticmethod
    def normalize(text: str) -> str:
        """
        Normalise un texte en le convertissant en minuscules et supprimant les accents.
        
        Args:
            text (str): Texte à normaliser
            
        Returns:
            str: Texte normalisé
        """
        # Convertir en minuscules
        text = text.lower()
        
        # Supprimer les accents (simple version)
        accents = {
            'à': 'a', 'â': 'a', 'ä': 'a', 'á': 'a',
            'è': 'e', 'ê': 'e', 'ë': 'e', 'é': 'e',
            'ì': 'i', 'î': 'i', 'ï': 'i', 'í': 'i',
            'ò': 'o', 'ô': 'o', 'ö': 'o', 'ó': 'o',
            'ù': 'u', 'û': 'u', 'ü': 'u', 'ú': 'u',
            'ç': 'c', 'ñ': 'n'
        }
        for accent, replace in accents.items():
            text = text.replace(accent, replace)
        
        return text
    
    @staticmethod
    def remove_punctuation(text: str) -> str:
        """
        Supprime la ponctuation d'un texte.
        
        Args:
            text (str): Texte à nettoyer
            
        Returns:
            str: Texte sans ponctuation
        """
        return text.translate(str.maketrans('', '', string.punctuation))
    
    @staticmethod
    def tokenize(text: str) -> List[str]:
        """
        Divise un texte en mots (tokens).
        
        Args:
            text (str): Texte à tokenizer
            
        Returns:
            List[str]: Liste des mots
        """
        # Supprimer la ponctuation et diviser par espaces
        text = TextNormalizer.remove_punctuation(text)
        return text.split()


class SimilarityCalculator:
    """
    Classe pour calculer la similarité entre textes.
    Utilise sentence-transformers pour les embeddings vectoriels.
    """
    
    def __init__(self):
        """Initialise le modèle d'embeddings."""
        if not EMBEDDINGS_AVAILABLE:
            raise ImportError("sentence-transformers n'est pas installé!")
        
        # Charger un modèle pré-entraîné légé en français
        # 'distiluse-base-multilingual-v2' est rapide et supporté en français
        print("🔄 Chargement du modèle d'embeddings... (première utilisation peut prendre du temps)")
        self.model = SentenceTransformer('distiluse-base-multilingual-v2')
        print("✅ Modèle chargé!")
    
    def get_embedding(self, text: str) -> np.ndarray:
        """
        Convertit un texte en vecteur (embedding).
        
        Args:
            text (str): Texte à convertir
            
        Returns:
            np.ndarray: Vecteur de dimension 512
        """
        return self.model.encode(text, convert_to_tensor=True)
    
    def get_embeddings(self, texts: List[str]) -> List[np.ndarray]:
        """
        Convertit une liste de textes en vecteurs.
        
        Args:
            texts (List[str]): Liste de textes
            
        Returns:
            List[np.ndarray]: Liste de vecteurs
        """
        return self.model.encode(texts, convert_to_tensor=True)
    
    def compute_similarity(self, text1: str, text2: str) -> float:
        """
        Calcule la similarité entre deux textes.
        Retourne une valeur entre 0 et 1 (1 = identique, 0 = très différent).
        
        Args:
            text1 (str): Premier texte
            text2 (str): Deuxième texte
            
        Returns:
            float: Score de similarité entre 0 et 1
        """
        embed1 = self.get_embedding(text1)
        embed2 = self.get_embedding(text2)
        
        # Utiliser la similarité cosinus
        similarity = util.pytorch_cos_sim(embed1, embed2).item()
        return float(similarity)
    
    def find_most_similar(self, query: str, candidates: List[str], top_k: int = 1) -> List[Tuple[str, float]]:
        """
        Trouve les textes les plus similaires à une requête.
        
        Args:
            query (str): Texte de requête
            candidates (List[str]): Liste de textes candidats
            top_k (int): Nombre de résultats à retourner
            
        Returns:
            List[Tuple[str, float]]: Liste de (texte, similarité) triée par score
        """
        if not candidates:
            return []
        
        # Encoder tous les textes
        query_embedding = self.get_embedding(query)
        candidate_embeddings = self.get_embeddings(candidates)
        
        # Calculer les similarités
        similarities = util.pytorch_cos_sim(query_embedding, candidate_embeddings)[0]
        
        # Récupérer les top_k résultats
        top_results = []
        for idx in similarities.argsort(descending=True)[:top_k]:
            idx = idx.item()
            score = similarities[idx].item()
            top_results.append((candidates[idx], score))
        
        return top_results


class KeywordExtractor:
    """
    Classe pour extraire les mots-clés d'un texte.
    Utile pour identifier rapidement le sujet.
    """
    
    # Mots vides (stopwords) en français
    STOPWORDS = {
        'le', 'la', 'les', 'de', 'des', 'un', 'une', 'et', 'ou', 'mais',
        'est', 'sont', 'avoir', 'avoir', 'être', 'être', 'avec', 'dans',
        'sur', 'pour', 'par', 'ce', 'cet', 'cette', 'ces', 'qui', 'que',
        'quoi', 'quel', 'quelle', 'à', 'au', 'aux', 'je', 'tu', 'il',
        'elle', 'nous', 'vous', 'ils', 'elles', 'me', 'te', 'se', 'lui',
        'leur', 'mon', 'ton', 'son', 'notre', 'votre', 'peux', 'peut',
        'pouvez', 'pourrais', 'pourrait', 'qu', 'c', 'ça'
    }
    
    @staticmethod
    def extract_keywords(text: str, top_k: int = 5) -> List[str]:
        """
        Extrait les mots-clés d'un texte en supprimant les stopwords.
        
        Args:
            text (str): Texte à analyser
            top_k (int): Nombre de mots-clés à retourner
            
        Returns:
            List[str]: Liste des mots-clés les plus importants
        """
        # Normaliser
        text = TextNormalizer.normalize(text)
        text = TextNormalizer.remove_punctuation(text)
        
        # Tokenizer
        tokens = TextNormalizer.tokenize(text)
        
        # Filtrer les stopwords et mots trop courts
        keywords = [
            token for token in tokens
            if token not in KeywordExtractor.STOPWORDS and len(token) > 2
        ]
        
        # Retourner les top_k (ou tous s'il y en a moins)
        return keywords[:top_k]
    
    @staticmethod
    def match_keywords(text: str, keyword_list: List[str]) -> Set[str]:
        """
        Trouve quels mots-clés d'une liste sont présents dans le texte.
        
        Args:
            text (str): Texte à analyser
            keyword_list (List[str]): Liste de mots-clés à chercher
            
        Returns:
            Set[str]: Ensemble des mots-clés trouvés
        """
        text_normalized = TextNormalizer.normalize(text)
        matches = set()
        
        for keyword in keyword_list:
            if TextNormalizer.normalize(keyword) in text_normalized:
                matches.add(keyword)
        
        return matches


# Fonction utilitaire pour faire un fallback sur la similarité simple si embeddings indisponible
def simple_similarity(text1: str, text2: str) -> float:
    """
    Calcule une similarité simple basée sur les mots-clés communs.
    Utilisée si sentence-transformers n'est pas disponible.
    
    Args:
        text1 (str): Premier texte
        text2 (str): Deuxième texte
        
    Returns:
        float: Score de similarité entre 0 et 1
    """
    keywords1 = set(TextNormalizer.tokenize(TextNormalizer.normalize(text1)))
    keywords2 = set(TextNormalizer.tokenize(TextNormalizer.normalize(text2)))
    
    if not keywords1 or not keywords2:
        return 0.0
    
    # Intersection divisée par union (Jaccard similarity)
    intersection = len(keywords1 & keywords2)
    union = len(keywords1 | keywords2)
    
    return intersection / union if union > 0 else 0.0
