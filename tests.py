"""Tests du jalon 1 : lancer « python tests.py ».
Règle : rien ne doit s'afficher sauf les titres (« avec ... ») et les combats.
Chaque « KO » indique précisément le test qui a échoué."""
from guerrier import Guerrier
from archer import Archer
from magicien import Magicien
from monstre import Monstre, creer_monstre
from labyrinthe import Labyrinthe, MUR, VIDE
from jeu import combat, entrer_case


# ---------------- Guerrier ----------------
print("avec Conan (Guerrier)")
conan = Guerrier("Conan", 40, 6)
if conan.get_force() != 6:
    print("KO guerrier get_force")
if conan.get_armure() != 2:
    print("KO guerrier armure par défaut")
if conan.attaquer() != 6:
    print("KO guerrier attaquer = force")

conan.subir_degats(5)                     # 5 - 2 d'armure = 3 PV perdus
if conan.get_pv() != 37:
    print("KO guerrier armure : PV attendus 37, obtenus", conan.get_pv())

conan.subir_degats(1)                     # 1 - 2 = -1 -> 0 dégât
if conan.get_pv() != 37:
    print("KO guerrier dégâts négatifs : PV attendus 37, obtenus", conan.get_pv())

conan.boire_potion()                      # +15 mais jamais au-dessus de 40
if conan.get_pv() != 40:
    print("KO guerrier potion : PV attendus 40, obtenus", conan.get_pv())


# ---------------- Archer ----------------
print("avec Robin (Archer)")
robin = Archer("Robin", 40, 0.85, 0)
if robin.attaquer() != 2:
    print("KO archer sans flèche : coup de dague attendu (2)")

robin = Archer("Robin", 40, 0.85, 15)
if str(robin) != "Robin (40/40 PV) [15 flèches]":
    print("KO archer __str__ :", str(robin))
robin.attaquer()
if robin.get_fleches() != 14:
    print("KO archer : une flèche doit être consommée")

robin_parfait = Archer("Robin", 40, 1, 5)  # dextérité 1 : touche toujours
if robin_parfait.attaquer() != 10:
    print("KO archer dextérité 1 : 10 dégâts attendus")


# ---------------- Magicien ----------------
print("avec Merlin (Magicien)")
merlin = Magicien("Merlin", 30, 40)
if str(merlin) != "Merlin (30/30 PV) [40 mana]":
    print("KO magicien __str__ :", str(merlin))
if merlin.attaquer() != 12:
    print("KO magicien boule de feu (12)")
if merlin.get_mana() != 35:
    print("KO magicien mana après boule de feu : attendu 35")

merlin.boire_potion()
if merlin.get_mana() != 40:
    print("KO magicien potion : le mana doit revenir au maximum")

merlin_5 = Magicien("Merlin", 30, 5)      # cas limite : 5 de mana suffit
if merlin_5.attaquer() != 12:
    print("KO magicien avec exactement 5 de mana : boule de feu attendue")
if merlin_5.attaquer() != 2:               # il reste 0 de mana
    print("KO magicien sans assez de mana : coup de bâton attendu (2)")

merlin_3 = Magicien("Merlin", 30, 3)
merlin_3.attaquer()
if merlin_3.get_mana() != 3:
    print("KO magicien : le mana ne doit pas baisser avec le bâton")


# ---------------- Monstre ----------------
print("avec le gobelin (Monstre)")
gobelin = Monstre("Gobelin", 10, 1, 4)
if gobelin.get_degats_max() != 4:
    print("KO monstre get_degats_max")
for i in range(100):
    degats = gobelin.attaquer()
    if degats < 1 or degats > 4:
        print("KO dégâts du gobelin hors limites :", degats)

dragon = creer_monstre("D")
if dragon.get_nom() != "Dragon" or dragon.get_pv() != 35:
    print("KO creer_monstre('D') :", dragon)


# ---------------- Labyrinthe ----------------
print("avec le labyrinthe (niveau 1)")
laby = Labyrinthe("niveaux/niveau1.txt")
if laby.get_depart() != (1, 1):
    print("KO départ : attendu (1, 1), obtenu", laby.get_depart())
if laby.get_case(1, 1) != VIDE:
    print("KO le H doit être remplacé par un couloir")
if laby.get_case(0, 0) != MUR:
    print("KO get_case(0, 0) : mur attendu")
if laby.get_case(-1, 5) != MUR or laby.get_case(5, 100) != MUR:
    print("KO get_case en dehors de la grille : mur attendu")
if laby.get_case(6, 5) != "G":
    print("KO get_case(6, 5) : gobelin attendu")

laby.vider_case(6, 5)
if laby.get_case(6, 5) != VIDE:
    print("KO vider_case")

print("decrire en (1, 1) -> doit afficher seulement sud :")
laby.decrire((1, 1))


# ---------------- jeu.py : combat ----------------
print("avec combat (Conan contre un gobelin, doit gagner)")
conan = Guerrier("Conan", 40, 6)
if combat(conan, creer_monstre("G")) != True:
    print("KO combat : Conan doit battre un gobelin")


# ---------------- jeu.py : entrer_case ----------------
print("avec entrer_case")
laby = Labyrinthe("niveaux/niveau1.txt")
conan = Guerrier("Conan", 40, 6)

if entrer_case(conan, laby, (0, 0)) != False:           # mur
    print("KO entrer_case mur : False attendu")
if entrer_case(conan, laby, (2, 1)) != True:            # couloir
    print("KO entrer_case couloir : True attendu")

if entrer_case(conan, laby, (6, 5)) != True:            # gobelin
    print("KO entrer_case monstre : Conan doit gagner et entrer")
if laby.get_case(6, 5) != VIDE:
    print("KO entrer_case monstre : la case doit être vidée")

conan.subir_degats(22)                                  # 20 PV perdus avec l'armure
pv_avant = conan.get_pv()
if entrer_case(conan, laby, (3, 17)) != True:           # potion
    print("KO entrer_case potion : True attendu")
if conan.get_pv() != min(40, pv_avant + 15):
    print("KO entrer_case potion : PV pas rendus")
if laby.get_case(3, 17) != VIDE:
    print("KO entrer_case potion : la case doit être vidée")

#* Jalon 2 : enlever les # devant les lignes suivantes
    print("Jalon 2")
    from labyrinthe import Labyrinthe
    from agent import Agent
    agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
    if agent.pertes_au_pire("D") != 35:
     print("KO")
     sortie = agent.chercher_sortie(agent.construire_arbre())
    if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
       print("KO")
    if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
       print("KO")
from noeud import Noeud
racine = Noeud((1, 1))
a = Noeud((2, 1), racine)
b = Noeud((3, 1), a)
if b.profondeur() != 2:
    print("KO profondeur")

print("Fin des tests. Se sont-ils tous bien passés ???")
