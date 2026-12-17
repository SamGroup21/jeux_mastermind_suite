from random import *
import random
import MMengine

# def fonctionPerso():
#     print("appel de la fonction perso")
    
    



def strategieNaive(taille: int, couleurs: list[str], liste_proposition: list[list[str]]) -> list[str]:
   
        proposition = []
        for indice in range(taille):
            couleur_choisie = random.choice(couleurs)
            proposition.append(couleur_choisie)
            
        if proposition not in liste_proposition:
            return proposition

        return proposition

def strategieInforme(taille:int,couleurs:list[str],liste_propositons:list[list[str]]) -> list[str]:
    
    

def faireProposition(
    n: int,
    l: int,
    liste_proposition: list[list[str]],
    r: tuple[int, int],
    taille: int,
    couleurs: list[str],
    u: list,
) -> list[str]:

    return strategieNaive(taille, couleurs, liste_proposition)
    

# def faireProposition(n:int,l:int,p:list[list[str]],r:tuple[int,int],t:int,c:list[str],u:list)->list[str]:
#     print(f"{n=}")
#     print(f"{u=}")
#     fonctionPerso()
#     if u==[]:
#         u.append([n,"*"])
#     else :
#         u.append([n,u[-1][1]+"#"])
#     return [c[0]]*t

def main() :
    print("appel de la fonction main")
    print(faireProposition(2, 15, [], (0,0),5, ["Rouge","Vert","Bleu","Jaune","Orange","Violet","Gris","Rose","Marron"], []))
    
main()
print()



    