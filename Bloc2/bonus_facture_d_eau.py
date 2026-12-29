#Le programme demande : le volume en m³. Il affiche : le prix à payer, ou un message d’erreur si le volume est négatif.
volume = float(input("Volume en m3 : "))
if volume<0:
    print("Erreur: volume negatif")
elif volume<=6:
    prix=volume*2
    print("A payer : ",prix,"DH")
elif volume<=20:
    prix=(12+(volume-6)*5)
    print("A payer : ",prix,"DH")
else :
    prix=(82+(volume-20)*8)
    print("A payer : ",prix,"DH")

