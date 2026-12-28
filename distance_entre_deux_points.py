import math
x1 = float (input("Entrer la 1ère point :"))
y1 = float (input("Entrer la 2 ème point :"))
x2 = float (input("Entrer la 3 ème point :"))
y2 = float (input("Entrer la 4 ème point :"))
distance = math.sqrt((x2-x1)**2+(y2-y1)**2)
print(f"la distance entre les deux points est : {distance:.2f}")