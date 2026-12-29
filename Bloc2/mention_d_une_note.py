Note=float(input("Saisir une note svp : "))
if Note>=16:
    print("Mention très bien!")
elif Note>=14 and Note<16:
    print("Mention bien!")
elif Note>=12 and Note<14:
    print("Mention assez bien")
elif Note>=10 and Note<12:
    print("Mention passable")
elif Note<10 and Note>0:
    print("Non admis")
else:
    print("Note invalid")
    