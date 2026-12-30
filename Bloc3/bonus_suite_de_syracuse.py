#Le programme demande : le nombre de départ. Il affiche : le nombre d’étapes et le plus grand nombre rencontré.
n=int(input("Entrer un nombre :"))
print("Départ : ",n)
max=n
compteur=0
while n!=1:
    if n%2==0:
        n=n//2
        compteur+=1
    else:
        n=n*3+1
        compteur+=1
    if n>max:
        max=n

print(compteur,"étapes","maximum",max)