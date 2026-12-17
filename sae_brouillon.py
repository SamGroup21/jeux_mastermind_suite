from random import *
# from MASTERMIND_inverse.MMengine import *

def fonctionPerso():
    print("appel de la fonction perso")
    
    
import random


def strategieNaive(t: int, c: list[str], p: list[list[str]]) -> list[str]:
    # je limite le nombre de tentatives pour éviter une boucle infinie
    # au cas où presque toutes les combinaisons auraient déjà été joue.
    max_essais = 100
    for tentative in range(max_essais):
        proposition = []
        # je tire t couleurs une par une avec remise (les doublons sont possibles).
        for indice in range(t):
            couleur_choisie = random.choice(c)
            proposition.append(couleur_choisie)

        # je vérifie que cette proposition n'a pas déjà été faite avant.
        if proposition not in p:
            return proposition

    return proposition


def faireProposition(
    n: int,
    l: int,
    p: list[list[str]],
    r: tuple[int, int],
    t: int,
    c: list[str],
    u: list,
) -> list[str]:
    # La stratégie naïve ne regarde ni l'historique des scores (r)
    # ni la mémoire (u), elle tire simplement un coup au hasard.
    return strategieNaive(t, c, p)
    

def faireProposition(n:int,l:int,p:list[list[str]],r:tuple[int,int],t:int,c:list[str],u:list)->list[str]:
    print(f"{n=}")
    print(f"{u=}")
    fonctionPerso()
    if u==[]:
        u.append([n,"*"])
    else :
        u.append([n,u[-1][1]+"#"])
    return [c[0]]*t

def main() :
    



    