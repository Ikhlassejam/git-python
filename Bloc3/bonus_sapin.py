#Le programme demande : une hauteur. Il affiche : un sapin centré, avec une ligne par étage.

H=int(input("entrer une hauteur : "))
for i in range(1,H+1):
    print( " " * (H-i) + "*"*(2*i-1))