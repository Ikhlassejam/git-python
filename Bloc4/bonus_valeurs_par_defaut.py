def calcul_total(prix, remise=0, frais=5):
    prix=prix-(prix*remise/100)+frais
    return prix
print(calcul_total(200, 20))