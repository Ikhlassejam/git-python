#Quel est le type de 12, de "12" et de 12.5 ?
print(type(12),type("12"),type(12.5))
#Demande un nombre et affiche son double. Fais-le d’abord sans int()
x=int(input("donner un nombre : "))
print("Son double est:" ,x*2)
#a vaut 1 et b vaut 2. Échange leurs valeurs.
a = 1
b = 2
x = a
a = b
b = x
print("les valeurs de a et b:",a,b)