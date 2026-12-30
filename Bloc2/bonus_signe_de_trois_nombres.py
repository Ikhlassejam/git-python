#Le programme demande : trois nombres. Il affiche : « positif », « négatif » ou « nul ».
a=int(input("a: "))
b=int(input("b: "))
c=int(input("c: "))
if a==0 and b==0 and c==0:
    print("nul")
else:
    compteur=0
    if a<0:
        compteur+=1
    if b<0:
        compteur+=1
    if c<0:
        compteur+=1
    if compteur%2==0:
        print("positif")
    else:
        print("negatif")