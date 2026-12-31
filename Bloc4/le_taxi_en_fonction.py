#Au bloc 2, ton programme calculait le prix d’une course en taxi. Mets ce calcul dans une fonction, pour pouvoir le réutiliser partout.
def prix_course(prix_compteur, Heure):
    if (Heure<0 and Heure>=24) or prix_compteur<0 :
        return "erreur!!"
    elif Heure>=20 or Heure<6:
        return prix_compteur*1.5
    else :
        return  prix_compteur


assert prix_course(10,19) == 10
assert prix_course(10,20) == 15
assert prix_course(10,5) == 15
print("Tout ça se passe bien")