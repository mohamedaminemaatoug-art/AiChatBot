"""
📚 examples.py - Exemples d'utilisation du chatbot
=================================================

Ce fichier montre différentes façons d'utiliser le chatbot
en tant que module dans votre code personnel.

À exécuter avec: python examples.py
"""

from chatbot import Chatbot
from nlp_utils import SimilarityCalculator, TextNormalizer, KeywordExtractor


def example_1_basic_usage():
    """Exemple 1: Utilisation basique du chatbot"""
    print("\n" + "="*60)
    print("📖 EXEMPLE 1: Utilisation Basique")
    print("="*60)
    
    # Créer une instance du chatbot
    bot = Chatbot("knowledge_base.json")
    
    # Avoir une petite conversation
    questions = [
        "Bonjour!",
        "C'est quoi l'IA?",
        "Merci beaucoup",
        "Au revoir!"
    ]
    
    for question in questions:
        print(f"\n👤 Question: {question}")
        response, metadata = bot.process_input(question)
        print(f"🤖 Réponse: {response}")
        print(f"   Intent: {metadata['intent']} (confiance: {metadata['confidence']:.2f})")


def example_2_debug_mode():
    """Exemple 2: Mode debug pour comprendre le processus"""
    print("\n" + "="*60)
    print("🔍 EXEMPLE 2: Mode Debug")
    print("="*60)
    
    bot = Chatbot("knowledge_base.json")
    
    # Mode debug affiche les étapes de détection
    user_input = "Comment ça marche, l'intelligence artificielle?"
    print(f"\n👤 Question: {user_input}\n")
    
    response, metadata = bot.process_input(user_input, debug=True)
    print(f"\n🤖 Réponse: {response}")


def example_3_memory():
    """Exemple 3: Accéder à l'historique/mémoire"""
    print("\n" + "="*60)
    print("💾 EXEMPLE 3: Mémoire de Conversation")
    print("="*60)
    
    bot = Chatbot("knowledge_base.json")
    
    # Générer une conversation
    messages = ["Bonjour", "Qui es-tu?", "Merci!"]
    
    for msg in messages:
        bot.process_input(msg)
    
    # Afficher l'historique
    bot.memory.print_history()
    
    # Accéder directement aux messages
    print("\n📊 Accès programmatique:")
    for idx, msg in enumerate(bot.memory.get_history(), 1):
        print(f"{idx}. [{msg['role']}] {msg['content']}")


def example_4_nlp_utils():
    """Exemple 4: Utiliser directement les utilitaires NLP"""
    print("\n" + "="*60)
    print("🧠 EXEMPLE 4: Utilitaires NLP Directs")
    print("="*60)
    
    # 1. Normalisation
    print("\n1️⃣ Normalisation du texte:")
    texte_original = "Çà Va? J'aime Python!"
    texte_normalise = TextNormalizer.normalize(texte_original)
    print(f"   Original: {texte_original}")
    print(f"   Normalisé: {texte_normalise}")
    
    # 2. Extraction de mots-clés
    print("\n2️⃣ Extraction de mots-clés:")
    texte = "Je veux apprendre Python et l'intelligence artificielle"
    mots_cles = KeywordExtractor.extract_keywords(texte, top_k=5)
    print(f"   Texte: {texte}")
    print(f"   Mots-clés: {mots_cles}")
    
    # 3. Comparaison de similarité
    print("\n3️⃣ Similarité entre textes:")
    try:
        calc = SimilarityCalculator()
        
        texte1 = "Bonjour, ça va?"
        texte2 = "Salut, comment tu vas?"
        texte3 = "Quel est ton âge?"
        
        sim1 = calc.compute_similarity(texte1, texte2)
        sim2 = calc.compute_similarity(texte1, texte3)
        
        print(f"   Texte 1: '{texte1}'")
        print(f"   Texte 2: '{texte2}'")
        print(f"   Similarité: {sim1:.2f}")
        print(f"\n   Texte 3: '{texte3}'")
        print(f"   Similarité avec Texte 1: {sim2:.2f}")
    except ImportError:
        print("   ⚠️  SimilarityCalculator nécessite sentence-transformers")


def example_5_custom_kb():
    """Exemple 5: Utiliser une base de connaissances personnalisée"""
    print("\n" + "="*60)
    print("📚 EXEMPLE 5: Base de Connaissances Personnalisée")
    print("="*60)
    
    import json
    
    # Créer une KB personnalisée en mémoire
    custom_kb = {
        "sports": [
            {
                "keywords": ["football", "rugby", "sport", "match"],
                "responses": [
                    "Je adore les sports! Quel est votre sport préféré?",
                    "Les sports sont excellents pour la santé!"
                ],
                "intent": "sports"
            }
        ],
        "greetings": [
            {
                "keywords": ["bonjour", "salut"],
                "responses": ["Salut! Comment ça va?"],
                "intent": "greeting"
            }
        ],
        "default": [
            {
                "keywords": [],
                "responses": ["Je ne suis pas sûr, peux-tu reformuler?"],
                "intent": "unknown"
            }
        ]
    }
    
    # Sauvegarder temporairement
    with open("custom_kb.json", "w", encoding="utf-8") as f:
        json.dump(custom_kb, f, ensure_ascii=False)
    
    # Utiliser avec le chatbot
    bot = Chatbot("custom_kb.json")
    
    print("\nTest avec la KB personnalisée:")
    response, _ = bot.process_input("Bonjour!")
    print(f"🤖 Réponse: {response}")
    
    response, _ = bot.process_input("J'adore le football!")
    print(f"🤖 Réponse: {response}")


def example_6_batch_processing():
    """Exemple 6: Traiter plusieurs messages en batch"""
    print("\n" + "="*60)
    print("📦 EXEMPLE 6: Traitement en Batch")
    print("="*60)
    
    bot = Chatbot("knowledge_base.json")
    
    # Simuler plusieurs utilisateurs
    users = [
        {"name": "Alice", "messages": ["Bonjour!", "C'est quoi Python?"]},
        {"name": "Bob", "messages": ["Salut!", "Merci pour ton aide"]},
        {"name": "Charlie", "messages": ["Au revoir!"]}
    ]
    
    results = []
    
    for user in users:
        print(f"\n👤 {user['name']}:")
        for msg in user['messages']:
            response, metadata = bot.process_input(msg)
            results.append({
                'user': user['name'],
                'message': msg,
                'response': response,
                'intent': metadata['intent']
            })
            print(f"   Q: {msg}")
            print(f"   A: {response}")
    
    # Statistiques
    print(f"\n📊 Statistiques:")
    print(f"   Total messages traités: {len(results)}")
    intents = {}
    for r in results:
        intents[r['intent']] = intents.get(r['intent'], 0) + 1
    print(f"   Intentions détectées: {intents}")


def example_7_error_handling():
    """Exemple 7: Gestion des erreurs"""
    print("\n" + "="*60)
    print("🛡️ EXEMPLE 7: Gestion des Erreurs")
    print("="*60)
    
    bot = Chatbot("knowledge_base.json")
    
    test_cases = [
        "",  # Entrée vide
        "   ",  # Espaces seulement
        "!!!!!",  # Seulement ponctuation
        "a"*1000,  # Texte très long
        "Bonjour! C'est super!"  # Texte normal
    ]
    
    for test in test_cases:
        try:
            response, metadata = bot.process_input(test)
            print(f"✅ Input: {test[:50]}... → {response[:50]}...")
        except Exception as e:
            print(f"❌ Input: {test[:50]}... → Erreur: {e}")


def run_all_examples():
    """Lance tous les exemples"""
    print("\n" + "🎓"*30)
    print("EXEMPLES D'UTILISATION DU CHATBOT")
    print("🎓"*30)
    
    try:
        example_1_basic_usage()
        example_2_debug_mode()
        example_3_memory()
        example_4_nlp_utils()
        example_5_custom_kb()
        example_6_batch_processing()
        example_7_error_handling()
        
        print("\n" + "="*60)
        print("✅ Tous les exemples ont été exécutés avec succès!")
        print("="*60)
    
    except Exception as e:
        print(f"\n❌ Erreur lors de l'exécution des exemples: {e}")


if __name__ == "__main__":
    # Vous pouvez aussi exécuter un exemple spécifique:
    # example_1_basic_usage()
    # example_4_nlp_utils()
    
    # Ou tous les exemples:
    run_all_examples()
