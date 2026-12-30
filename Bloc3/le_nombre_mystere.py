#Le programme demande : un nombre, encore et encore, jusqu’à ce que ce soit 37. Il affiche : « Trop petit » ou « Trop grand » après chaque essai, puis le nombre d’essais à la fin.
Compteur=0
nombre = 0
while nombre!=37:
    nombre=int(input("entrer un nombre :\n"))
    Compteur+=1    
    if nombre>37:
        print("Trop grand!")
    elif nombre<37:
        print("trop petit!")

print ("Bravo,trouvé en",Compteur,"essais")

