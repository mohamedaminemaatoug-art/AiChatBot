"""
🚀 setup.py - Script d'installation et configuration
====================================================

Exécutez ce fichier pour configurer complètement le chatbot.

Utilisation:
    python setup.py
"""

import os
import sys
import subprocess
import json
from pathlib import Path

class ChatbotSetup:
    """Classe pour gérer la configuration initiale du chatbot"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.required_files = [
            'main.py',
            'chatbot.py',
            'intent_manager.py',
            'nlp_utils.py',
            'memory.py',
            'knowledge_base.json',
            'config.py'
        ]
        self.required_packages = [
            'sentence-transformers',
            'torch'
        ]
    
    def print_header(self, text):
        """Affiche un header formaté"""
        print("\n" + "="*60)
        print(f"🤖 {text}")
        print("="*60)
    
    def print_step(self, step_num, text):
        """Affiche une étape"""
        print(f"\n[{step_num}] {text}")
    
    def check_files(self):
        """Vérifie que tous les fichiers nécessaires existent"""
        self.print_step("1", "Vérification des fichiers...")
        
        missing_files = []
        for filename in self.required_files:
            filepath = self.project_root / filename
            if not filepath.exists():
                missing_files.append(filename)
                print(f"   ❌ Manquant: {filename}")
            else:
                print(f"   ✅ Trouvé: {filename}")
        
        if missing_files:
            print(f"\n⚠️  {len(missing_files)} fichier(s) manquant(s)!")
            return False
        else:
            print("\n✅ Tous les fichiers sont présents!")
            return True
    
    def check_python_version(self):
        """Vérifie la version de Python"""
        self.print_step("2", "Vérification de la version Python...")
        
        version = sys.version_info
        print(f"   Python {version.major}.{version.minor}.{version.micro}")
        
        if version.major < 3 or (version.major == 3 and version.minor < 7):
            print("   ❌ Python 3.7+ requis!")
            return False
        else:
            print("   ✅ Version compatible")
            return True
    
    def install_dependencies(self):
        """Installe les dépendances"""
        self.print_step("3", "Installation des dépendances...")
        
        print("\n   Cela peut prendre plusieurs minutes...")
        print("   (Installation de PyTorch peut être longue)")
        
        try:
            # Installer depuis requirements.txt
            requirements_file = self.project_root / "requirements.txt"
            
            if requirements_file.exists():
                print(f"\n   Utilisation de {requirements_file}...")
                result = subprocess.run(
                    [sys.executable, "-m", "pip", "install", "-r", str(requirements_file)],
                    capture_output=True,
                    text=True
                )
            else:
                print("\n   Utilisation de la ligne de commande...")
                packages = " ".join(self.required_packages)
                result = subprocess.run(
                    [sys.executable, "-m", "pip", "install", *self.required_packages],
                    capture_output=True,
                    text=True
                )
            
            if result.returncode == 0:
                print("   ✅ Dépendances installées avec succès!")
                return True
            else:
                print("   ❌ Erreur lors de l'installation:")
                print(f"   {result.stderr}")
                return False
        
        except Exception as e:
            print(f"   ❌ Erreur: {e}")
            return False
    
    def verify_imports(self):
        """Vérifie que tous les modules peuvent être importés"""
        self.print_step("4", "Vérification des imports...")
        
        modules_to_test = [
            ('chatbot', 'Chatbot principal'),
            ('intent_manager', 'Gestionnaire d\'intentions'),
            ('nlp_utils', 'Utilitaires NLP'),
            ('memory', 'Gestion de mémoire'),
        ]
        
        all_good = True
        for module_name, description in modules_to_test:
            try:
                __import__(module_name)
                print(f"   ✅ {description}: OK")
            except ImportError as e:
                print(f"   ❌ {description}: {e}")
                all_good = False
        
        return all_good
    
    def test_knowledge_base(self):
        """Teste la base de connaissances"""
        self.print_step("5", "Vérification de la base de connaissances...")
        
        kb_file = self.project_root / "knowledge_base.json"
        
        try:
            with open(kb_file, 'r', encoding='utf-8') as f:
                kb = json.load(f)
            
            num_intents = len(kb)
            print(f"   ✅ Base de connaissances chargée: {num_intents} intentions")
            
            total_keywords = 0
            total_responses = 0
            for intent_name, intent_data in kb.items():
                for item in intent_data:
                    total_keywords += len(item.get('keywords', []))
                    total_responses += len(item.get('responses', []))
            
            print(f"   📊 Total: {total_keywords} mots-clés, {total_responses} réponses")
            return True
        
        except Exception as e:
            print(f"   ❌ Erreur: {e}")
            return False
    
    def test_chatbot(self):
        """Lance un test rapide du chatbot"""
        self.print_step("6", "Test de fonctionnement du chatbot...")
        
        try:
            from chatbot import Chatbot
            
            print("   Initialisation du chatbot...")
            bot = Chatbot("knowledge_base.json")
            
            print("   Envoi d'un message de test...")
            response, metadata = bot.process_input("Bonjour!")
            
            print(f"   ✅ Réponse reçue: {response[:50]}...")
            print(f"   📊 Métadonnées: Intent={metadata['intent']}, Confiance={metadata['confidence']:.2f}")
            
            return True
        
        except Exception as e:
            print(f"   ❌ Erreur: {e}")
            return False
    
    def run_setup(self):
        """Lance l'installation complète"""
        self.print_header("INSTALLATION DU CHATBOT IA")
        
        print(f"\n📁 Répertoire du projet: {self.project_root}")
        
        results = {
            "Fichiers": self.check_files(),
            "Python version": self.check_python_version(),
            "Dépendances": self.install_dependencies(),
            "Imports": self.verify_imports(),
            "Base de connaissances": self.test_knowledge_base(),
            "Test du chatbot": self.test_chatbot(),
        }
        
        # Résumé
        self.print_header("RÉSUMÉ DE L'INSTALLATION")
        
        all_passed = True
        for check_name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{status}: {check_name}")
            if not result:
                all_passed = False
        
        print("\n" + "="*60)
        
        if all_passed:
            print("\n🎉 Installation réussie!")
            print("\n🚀 Pour démarrer le chatbot, exécutez:")
            print("   python main.py")
            print("\n📚 Pour voir les exemples:")
            print("   python examples.py")
        else:
            print("\n⚠️  L'installation a rencontré des problèmes.")
            print("Vérifiez les erreurs ci-dessus.")
        
        return all_passed

def main():
    """Fonction principale"""
    setup = ChatbotSetup()
    success = setup.run_setup()
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
