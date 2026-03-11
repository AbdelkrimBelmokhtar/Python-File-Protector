# File Protector Pro

## Description
Ce projet est une application de cybersécurité développée en Python. Elle permet de protéger des fichiers locaux par un chiffrement AES-128 (via la bibliothèque Fernet). L'outil génère une clé de sécurité unique et permet de chiffrer ou déchiffrer des données sensibles de manière simple et sécurisée.

## Structure du Projet
- main.py : Script principal contenant la logique de chiffrement.
- requirements.txt : Liste des dépendances nécessaires au projet.
- .gitignore : Fichier de configuration pour exclure les fichiers temporaires et l'environnement virtuel.

## Installation

1. Créer un environnement virtuel :
   python -m venv venv

2. Activer l'environnement virtuel :
   Sur Windows : .\venv\Scripts\activate
   Sur macOS/Linux : source venv/bin/activate

3. Installer les bibliothèques requises :
   pip install -r requirements.txt

## Utilisation

1. Pour lancer l'application :
   python File_protector.py

2. Fonctionnement :
   - Au premier lancement, le script génère un fichier 'secret.key'. Ce fichier est indispensable pour déchiffrer vos données ultérieurement. Ne le supprimez pas.
   - Suivez les instructions dans le terminal pour chiffrer ou déchiffrer vos fichiers.

## Sécurité
Ce projet utilise la bibliothèque 'cryptography'. Les clés sont stockées localement. Pour une sécurité optimale, assurez-vous de ne pas partager votre fichier .key.