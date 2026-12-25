# PokemonDevToolkit

Version : 0.1.0

## Objectif

Boite a outils de production automatisee pour les prototypes
Pokemon developpes avec Blender et Unreal Engine.

## Environnement de reference

- Windows 64 bits
- Python 3.13.13
- Blender 5.3.1
- Unreal Engine 5.9
- Git et Git LFS

## Architecture

- Config : configuration des logiciels et du projet.
- Core : services techniques communs.
- Blender : automatisation de Blender.
- Unreal : automatisation de Unreal Engine.
- Bridge : transfert des assets.
- AI : futures integrations IA.
- Validation : controle technique des assets.
- Tests : tests automatises.
- Templates : modeles de production.
- Workspace : fichiers temporaires.
- Logs : journaux locaux.

## Installation

Depuis le dossier Tools/PokemonDevToolkit :

    py -3.13 -m venv .venv

Copier Config/settings.example.json vers
Config/settings.local.json.

Renseigner les chemins locaux de Blender et Unreal Engine.

## Utilisation

Afficher la version :

    .\.venv\Scripts\python.exe main.py --version

Verifier l'environnement :

    .\.venv\Scripts\python.exe main.py doctor

Executer les tests :

    .\.venv\Scripts\python.exe -m unittest discover -s Tests -v

## Codes de sortie

- 0 : execution reussie.
- 1 : diagnostic en echec ou erreur interne.
- 2 : arguments de commande invalides.

## Versionnement

La configuration locale, les environnements virtuels,
les caches, les journaux et les fichiers temporaires
ne doivent pas etre envoyes sur GitHub.

## Etat actuel

La version 0.1.0 fournit le noyau technique, la configuration,
le diagnostic, l'execution de processus et la journalisation.

Les modules de production Blender, Unreal, Bridge et AI
seront implementes progressivement.
