#Le programme demande : l’article, son prix, la quantité, puis la remise en %. Il affiche : le total, la remise en dirhams et le prix à payer.
montant = int(input("Monnaie à rendre : "))

billet50 = montant // 50
montant = montant % 50

billet20 = montant // 20
montant = montant % 20

piece10 = montant // 10
montant = montant % 10

piece5 = montant // 5
montant = montant % 5

piece2 = montant // 2
montant = montant % 2

piece1 = montant // 1
montant = montant % 1

print("Billets de 50 :", billet50)
print("Billets de 20 :", billet20)
print("Pièces de 10 :", piece10)
print("Pièces de 5 :", piece5)
print("Pièces de 2 :", piece2)
print("Pièces de 1 :", piece1)