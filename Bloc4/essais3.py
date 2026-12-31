#Dans le deuxième exemple, pourquoi a vaut None ? Explique-le avec tes mots.

# a vaut none car il n y a pas de return dans la foncion il y a juste la fonction print qui affiche la valeur c est pour cela a=None

#Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne.
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")

#Transforme ton challenge « Mention d’une note » en fonction mention(note) qui renvoie un texte.


def mention_note(Note):
    if Note>=16:
        return("Mention très bien!")
    elif Note>=14 and Note<16:
        return("Mention bien!")
    elif Note>=12 and Note<14:
        return("Mention assez bien")
    elif Note>=10 and Note<12:
        return("Mention passable")
    elif Note<10 and Note>0:
        return("Non admis")
    else:
        return("Note invalid")
Note=float(input("Saisir une note svp : "))    
print(mention_note(Note))
    
