#Le programme demande : deux nombres. Il affiche : « Produit positif », « Produit négatif » ou « Produit nul ».

nombre1=int(input("entrer le premier nombre :"))
nombre2=int(input("entrer le deuxième nombre :"))
if nombre1*nombre2 ==0:
    print("ce produit est nul")
elif  nombre1*nombre2<0:
    print("ce produit est negatif")
else:
    print("ce produit est positif")
