#Écris calculation(a, b). Elle reçoit deux nombres. Elle renvoie leur somme et leur différence. Ensuite, range les deux résultats dans deux variables et affiche-les.

def calculation(a, b):
    return a+b,a-b
x=int(input("Saisir un nombre :"))
y=int(input("Saisir un autre nombre :"))
somme, difference = calculation(x,y)
print(somme,difference)