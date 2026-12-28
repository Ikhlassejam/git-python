import math
x1 = int (input("Entrer la 1ère point :"))
y1 = int (input("Entrer la 2 ème point :"))
x2 = int(input("Entrer la 3 ème point :"))
y2 = int(input("Entrer la 4 ème point :"))
distance = math.sqrt((x2-x1)**2+(y2-y1)**2)
print(f"la distance entre les deux points est : {distance:.2f}")