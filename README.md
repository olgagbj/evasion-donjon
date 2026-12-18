# L'Évasion du Donjon

Projet de Olga GBEDJI 100%-pas de binome TD13-16 Structures de données & Algorithmique, EIGSI

## Le jeu

(À COMPLÉTER : 2 ou 3 phrases sur le but du jeu, les héros, les monstres, l'agent)

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

    python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code
 
Un fichier par classe, et un seul point d'entrée (`main.py`).
 
| Fichier | Contenu |
| --- | --- |
| `personnage.py` | classe abstraite `Personnage` (fournie) |
| `guerrier.py`, `archer.py`, `magicien.py` | les trois types de héros |
| `monstre.py` | classe `Monstre` et fonction `creer_monstre` |
| `labyrinthe.py` | classe `Labyrinthe` : lecture de la carte, affichage, cases voisines |
| `jeu.py` | règles du jeu : `combat()` et `entrer_case()` |
| `noeud.py` | classe `Noeud` : l'arbre des chemins (jalon 2) |
| `agent.py` | classe `Agent` : joueur automatique (jalon 2) |
| `main.py` | menu et boucle de jeu |
| `tests.py` | tests |
| `niveaux/` | cartes des niveaux 1 et 2 |
| `PROMPTS.md` | journal d'utilisation de l'IA 
## État d'avancement
 
- **Jalon 1 : terminé.** On peut jouer à la main et s'échapper du niveau 1, en mode normal et en mode lumière.
- **Jalon 2 : partiel.** `noeud.py` et `agent.py` sont codés (arbre des chemins par parcours en largeur, plus court chemin, pertes au pire, chemin sûr), mais les choix 3 et 4 du menu de `main.py` ne sont pas encore reliés à l'agent.
 
## Utilisation de l'IA
 
L'IA (Claude) a été utilisée avec le fichier `AGENTS.md`. Tous les échanges significatifs sont tracés dans `PROMPTS.md`.