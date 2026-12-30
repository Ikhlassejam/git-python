#Le programme demande : un nombre. Il affiche : sa table, une ligne par calcul. Utilise une boucle for.
nombre=int(input("Entrer un nombre: "))
print("Table de :" ,nombre)
for i in range(1,11):
     resultat=i*nombre
     print(i,"x",nombre,"=",resultat)