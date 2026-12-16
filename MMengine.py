from random import *
import time
import MASTERMIND_inverse.MMia as MMia


def testerCombinaison(combinaison, secret):
    bienPlaces = sum(1 for i in range(len(combinaison)) if combinaison[i] == secret[i])
    malPlaces = sum(min(combinaison.count(c), secret.count(c)) for c in set(combinaison)) - bienPlaces
    
    return bienPlaces, malPlaces


def jouer():
    taille = 5
    couleurs = ["Rouge","Vert","Bleu","Jaune","Orange","Violet","Gris","Rose","Marron"]
    
    codeSecret = [choice(couleurs) for _ in range(taille)]
    print("le code a trouver est:",codeSecret)
    gagne = False
    essai = 1
    lesPropositions = []
    lesResultats = []
    userData = []
    
    duree=0
    while not gagne and essai <= 15:
        start = time.time()
        proposition = MMia.faireProposition(essai,15,lesPropositions,lesResultats,taille,couleurs,userData)
        end = time.time()
        duree = duree+(end-start)
        print("proposition :",proposition)
        resultat = testerCombinaison(proposition,codeSecret)
        print(resultat)
        lesPropositions.append(proposition)
        lesResultats.append(resultat)
        
        
        gagne = resultat[0]==taille
        if not gagne :
            
            essai+=1     
    return (gagne, essai,duree)



# l'appel de ma fonction faire propositon va se faire comme suit :

# proposition = MMia.faireProposition(essai, 15, lesPropositions, lesResultats, taille, couleurs, userData)













    
if __name__ == "__main__":
    total = jouer()
    print(total)
