"""
⚙️ config.py - Configuration du Chatbot
========================================

Ce fichier centralise la configuration du chatbot.
Facile à modifier sans toucher au code principal.
"""

# 🧠 Configuration NLP
NLP_CONFIG = {
    # Modèle d'embeddings à utiliser
    # Options: 'distiluse-base-multilingual-v2' (recommandé, léger)
    #          'all-MiniLM-L6-v2' (rapide)
    #          'all-mpnet-base-v2' (plus lourd mais plus précis)
    'embedding_model': 'distiluse-base-multilingual-v2',
    
    # Seuil de similarité pour la détection
    'similarity_threshold': 0.3,
    
    # Nombre de top résultats à retourner
    'top_k_results': 3,
}

# 💾 Configuration de la Mémoire
MEMORY_CONFIG = {
    # Nombre maximum de messages à conserver
    'max_history_size': 15,
    
    # Activer la sauvegarde en base de données (futur)
    'enable_persistence': False,
    
    # Chemin de la base de données
    'db_path': 'conversations.db',
}

# 🎯 Configuration des Intentions
INTENT_CONFIG = {
    # Activer l'apprentissage des nouvelles intentions
    'enable_learning': False,
    
    # Confiance minimale pour valider une intention
    'min_confidence': 0.2,
    
    # Stratégies à utiliser (ordre de priorité)
    'detection_strategies': ['keywords', 'similarity', 'simple_similarity'],
}

# 📚 Configuration de la Base de Connaissances
KB_CONFIG = {
    # Chemin vers la base de connaissances
    'kb_path': 'knowledge_base.json',
    
    # Nombre de réponses par intention
    'max_responses': 5,
    
    # Auto-charger les mises à jour
    'auto_reload': True,
}

# 🎨 Configuration de l'Interface
UI_CONFIG = {
    # Afficher les métadonnées par défaut
    'show_metadata': False,
    
    # Afficher les emojis
    'use_emojis': True,
    
    # Longueur maximale de l'affichage
    'max_display_length': 1000,
    
    # Couleurs (pour terminal compatible ANSI)
    'colors': {
        'user': '\033[94m',      # Bleu
        'bot': '\033[92m',       # Vert
        'debug': '\033[93m',     # Jaune
        'error': '\033[91m',     # Rouge
        'reset': '\033[0m'       # Reset
    }
}

# 📊 Configuration du Logging
LOGGING_CONFIG = {
    # Niveau de log: DEBUG, INFO, WARNING, ERROR
    'level': 'INFO',
    
    # Fichier de log
    'log_file': 'chatbot.log',
    
    # Format de log
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
}

# 🌐 Configuration API (pour extensions futures)
API_CONFIG = {
    # Host et port du serveur
    'host': '127.0.0.1',
    'port': 5000,
    
    # Mode debug
    'debug': False,
    
    # CORS activé
    'cors_enabled': True,
}

# Fonction pour charger la configuration
def get_config():
    """Retourne la configuration complète"""
    return {
        'nlp': NLP_CONFIG,
        'memory': MEMORY_CONFIG,
        'intent': INTENT_CONFIG,
        'kb': KB_CONFIG,
        'ui': UI_CONFIG,
        'logging': LOGGING_CONFIG,
        'api': API_CONFIG,
    }

# Fonction pour imprimer la configuration
def print_config():
    """Affiche la configuration complète"""
    config = get_config()
    print("\n⚙️ === CONFIGURATION DU CHATBOT ===")
    for section, values in config.items():
        print(f"\n📋 {section.upper()}:")
        for key, value in values.items():
            print(f"   {key}: {value}")
    print("\n" + "="*40)

if __name__ == "__main__":
    print_config()
