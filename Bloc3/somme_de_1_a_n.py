#Le programme demande : N. Il affiche : la somme de 1 à N. Utilise une boucle while
Compteur=0
Somme=0
N=int(input("entrer le nombre de jour:  "))
while Compteur<N:
    Compteur+=1
    Somme+=Compteur
print("Somme : ",Somme)