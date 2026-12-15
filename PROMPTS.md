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

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
