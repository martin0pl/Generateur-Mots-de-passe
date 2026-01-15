from random import randint
from string import ascii_lowercase, ascii_uppercase

def genererMDP(longueur):

    mdp = ""

    minuscules = list(ascii_lowercase)
    majuscules = list(ascii_uppercase)
    chiffres = [i for i in range(10)]
    caracSpeciaux = ['!','#','%','&','*','+',',','-','.','/',':',';','?','@','^','_','|','~']

    for i in range(longueur):
        nbAleatoire = randint(1,4)
        if nbAleatoire==1 :
            mdp += minuscules[randint(0,26-1)]
        elif nbAleatoire==2 :
            mdp += majuscules[randint(0,26-1)]
        elif nbAleatoire==3 :
            mdp += str(chiffres[randint(0,10-1)])
        else :
            mdp += caracSpeciaux[randint(0,len(caracSpeciaux)-1)]

    return mdp

print(genererMDP(24))