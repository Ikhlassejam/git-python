#Un nombre premier se divise seulement par 1 et par lui-même : 2, 3, 5, 7, 11.
#est_premier(n) renvoie True ou False.
#compter_premiers(limite) renvoie combien il y a de nombres premiers jusqu’à cette limite.

def est_premier(n):
    if n<2:
        return False
    i=2
    while i<=n-1 :
        if n%i==0:
            return False
        i=i+1
        
    return True 
print(est_premier(91))
def compter_premiers(limite):
    i=2
    compteur=0
    while i<=limite:
        if est_premier(i):
            compteur+=1
        i=i+1
    return compteur
print(compter_premiers(100))

