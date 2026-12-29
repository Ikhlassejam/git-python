#Demande un nombre et dis s’il est pair ou impair
nombre=int(input("donne moi un nombre :"))
if nombre%2 == 0 :
    print("ce nombre est pair")
else :
    print("ce nombre est impair")
#Écris le test note >= 10 avant le test note >= 14
note =int(input("entrer un nombre :"))
if note>=10 :
    print("note supérieure ou égale à 10")
elif note>=14:
    print("note supérieure ou égale à 14")   
#Écris la condition « la note est entre 0 et 20 », puis la condition contraire.
Note=int(input("entrer une note :"))
if Note>0 and Note<20:
    ("la note est entre 0 et 20")
else :
    ("la note n est pas entre 0 et 20")