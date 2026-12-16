# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Olga GBEDJI- Prénom NOM (B)
Outil(s) d'IA utilisé(s) : (ex. Copilot, Claude, ChatGPT... dans VS Code ou dans le navigateur)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? (ex. lu automatiquement par Copilot / copié en CLAUDE.md /
collé au début de chaque conversation ChatGPT)

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - AAAA-MM-JJ - Comprendre le personnage(auteur;Olga GBEDJI)

- **Objectif** : comprendre la classe abstraite Personnage fournie avant de coder les classes enfants
- **Prompt** : « tu peux m'expliquer personnage.py ? » + fichier personnage.py joint
- **Résultat** : explication bloc par bloc (ABC, attributs protégés, getters, max/min pour borner les PV, réutilisation de soigner(), méthode abstraite, __str__)
- **Gardé / rejeté** :
- **Vérifié** :from personnage import Personnage 
bob = Personnage("Bob", 10)
- **Appris** : Mon personnage Bob ne se crée pas car le décorateur @abstractmethod sur la fonction attaquer() bloque la création de l'objet. Même si j'enlevais @abstractmethod, ça ne marcherait quand même pas : Bob serait créé, mais le jeu planterait pendant un combat, car la fonction attaquer() de Personnage est vide. »


---

## Entrée 2 - AAAA-MM-JJ - Codé sans IA : codage (auteur:Olga GBEDJI) ...

- **Ce que j'ai codé moi-même** : guerrier.py,monstre.py et archer.py et magicien.py.
- **Difficulté rencontrée et comment je l'ai résolue** : j'ai eu plusieurs erreures et des problèmes de compréhension, je les aient résolue en suivant le terminal et d'autre part en commensant par écrire l'algorythme avant de coder

---
## Entrée N+1 - 2026-12-16 - Fonction combat() (auteur : A ou B)
- **Objectif** : coder le combat au tour par tour, avec l'affichage spécial pour le Guerrier
- **Prompt** : mes essais successifs (boucle while, isinstance), puis « donne le code entier avec guerrier inclus, tu me perds sinon »
- **Résultat** : l'IA m'a donné combat() en entier, après mes essais, puis m'a expliqué le print morceau par morceau. J'ai proposé moi-même de calculer les PV perdus avec les PV avant / après le coup, au lieu de refaire le calcul de l'armure. J'ai aussi simplifié le texte de l'affichage.
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :j'ai apprit la nuance dans l'utilisation des méthodes et l'utilistation de ininstance
## Entrée N+1 - 2026-12-16 - main.py : boucle de jeu jouer() (auteur : A ou B)
- **Objectif** : coder la boucle de jeu (affichage, lecture de la touche, déplacement, victoire, game over)
- **Prompt** : Je ne comprend pas bien ,veux tu m'expliquer et l'alogrythme et me guidé à trouver la réponse 
- **Résultat** : fonction donnée par l'IA, puis expliquée pas à pas, en texte, et ligne par ligne pour la partie entrer_case / position / SORTIE
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :à résoudre ce genre de problème

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
