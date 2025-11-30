#!/usr/bin/env python3
"""
⚡ QUICK START - Démarrage rapide du Chatbot IA
===============================================

Exécutez ce fichier si c'est votre première fois:
    python quick_start.py

Cela vous guidera étape par étape.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(title):
    """Affiche un titre stylisé"""
    print("\n" + "🤖" * 30)
    print(f"   {title}")
    print("🤖" * 30 + "\n")

def print_info(text):
    """Affiche un info"""
    print(f"ℹ️  {text}")

def print_success(text):
    """Affiche un succès"""
    print(f"✅ {text}")

def print_warning(text):
    """Affiche un avertissement"""
    print(f"⚠️  {text}")

def print_error(text):
    """Affiche une erreur"""
    print(f"❌ {text}")

def check_python():
    """Vérifie que Python 3.7+ est installé"""
    print_header("ÉTAPE 1: Vérification de Python")
    
    version = sys.version_info
    print_info(f"Version Python: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print_error("Python 3.7+ est requis!")
        return False
    
    print_success("Python version compatible")
    return True

def check_dependencies():
    """Vérifie les dépendances installées"""
    print_header("ÉTAPE 2: Vérification des dépendances")
    
    required = ['sentence_transformers', 'torch']
    missing = []
    
    for package in required:
        try:
            __import__(package.replace('-', '_'))
            print_success(f"{package} installé")
        except ImportError:
            print_warning(f"{package} manquant")
            missing.append(package)
    
    if missing:
        print_error(f"{len(missing)} dépendance(s) manquante(s)")
        print_info("Installation en cours...")
        
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
                check=True
            )
            print_success("Dépendances installées!")
            return True
        except subprocess.CalledProcessError:
            print_error("Erreur lors de l'installation")
            print_info("Essayez manuellement:")
            print("    pip install -r requirements.txt")
            return False
    
    return True

def check_files():
    """Vérifie que tous les fichiers du projet sont présents"""
    print_header("ÉTAPE 3: Vérification des fichiers du projet")
    
    required_files = [
        'main.py',
        'chatbot.py',
        'intent_manager.py',
        'nlp_utils.py',
        'memory.py',
        'knowledge_base.json'
    ]
    
    missing = []
    for filename in required_files:
        if Path(filename).exists():
            print_success(f"✓ {filename}")
        else:
            print_error(f"✗ {filename}")
            missing.append(filename)
    
    if missing:
        print_error(f"{len(missing)} fichier(s) manquant(s)")
        return False
    
    print_success("Tous les fichiers sont présents!")
    return True

def test_chatbot():
    """Lance un test du chatbot"""
    print_header("ÉTAPE 4: Test du Chatbot")
    
    try:
        print_info("Initialisation du chatbot...")
        from chatbot import Chatbot
        
        bot = Chatbot("knowledge_base.json")
        
        print_info("Test de traitement...")
        response, metadata = bot.process_input("Bonjour!")
        
        print_success(f"Réponse reçue!")
        print(f"\n   Input: 'Bonjour!'")
        print(f"   Output: '{response}'")
        print(f"   Intent: {metadata['intent']}")
        print(f"   Confiance: {metadata['confidence']:.2f}")
        
        return True
    
    except Exception as e:
        print_error(f"Erreur: {e}")
        return False

def main():
    """Exécute le quick start complet"""
    print("\n" + "="*60)
    print("🚀 DÉMARRAGE RAPIDE - CHATBOT IA")
    print("="*60)
    
    steps = [
        ("Vérification Python", check_python),
        ("Vérification dépendances", check_dependencies),
        ("Vérification fichiers", check_files),
        ("Test chatbot", test_chatbot),
    ]
    
    results = {}
    
    for step_name, step_func in steps:
        try:
            results[step_name] = step_func()
        except Exception as e:
            print_error(f"Erreur dans {step_name}: {e}")
            results[step_name] = False
    
    # Résumé final
    print_header("RÉSUMÉ DU SETUP")
    
    all_passed = True
    for step_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {step_name}")
        if not result:
            all_passed = False
    
    print("\n" + "="*60)
    
    if all_passed:
        print("\n🎉 TOUT EST PRÊT!")
        print("\n🚀 Démarrez le chatbot avec:")
        print("   python main.py")
        print("\n💡 Commandes disponibles:")
        print("   - Tapez votre question et appuyez sur Entrée")
        print("   - Tapez 'memory' pour voir l'historique")
        print("   - Tapez 'debug' pour voir les détails")
        print("   - Tapez 'exit' pour quitter")
        print("\n📚 Consultez README.md pour plus d'informations")
        
        # Demander si l'utilisateur veut lancer le chatbot maintenant
        print("\n" + "-"*60)
        response = input("\n🤖 Voulez-vous démarrer le chatbot maintenant? (o/n): ").lower()
        
        if response in ['o', 'oui', 'yes', 'y']:
            print("\nLancement du chatbot...\n")
            from chatbot import interactive_mode
            interactive_mode()
        else:
            print("\nD'accord! Lancez le chatbot quand vous êtes prêt:")
            print("   python main.py")
    
    else:
        print("\n⚠️  Le setup n'est pas complet.")
        print("Veuillez résoudre les erreurs ci-dessus.")
        print("\n📝 Consultez INSTALL_GUIDE.md pour plus d'aide.")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interruption utilisateur")
        sys.exit(1)
    except Exception as e:
        print_error(f"Erreur fatale: {e}")
        sys.exit(1)
