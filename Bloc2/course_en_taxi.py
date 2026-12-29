prix_compteur =float(input("Saisir le prix :"))
Heure=int(input("entrer l heure svp :"))
if (Heure<0 and Heure<23) or prix_compteur<0 :
    print("erreur!!")
elif Heure>=20 or Heure<6:
    print("A payer :",prix_compteur*1.5,"DH")
else :
    print("A payer : 10.00DH" )


