#Calculer un total
total = 0
for n in range(1, 4):
    total = total + n
    print( "total", total)
#Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ? Essaie, puis arrête le programme avec Ctrl+C.
n = 1
#while n <= 3:
    #n = n + 1
    #print("n à la sortie :", n)
#si tu oublies de faire n=n+1 la boucle risque de tourner indéfiniment!
#De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break
for i in range(1,10):
    if i==4:
        continue
    if i==8:
        break
    print(i)
#Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
while True:
    mot=input("Saisir un mot : ")
    if mot=="stop":
        break
    print("vous avez écrit: ",mot)
print("fin de programme!")