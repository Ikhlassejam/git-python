Durée_en_sec = int(input("entrer une durée en secondes"))
heures = Durée_en_sec //3600
minutes =( Durée_en_sec  % 3600)//60
secondes = Durée_en_sec % 60
print(f"{heures}h {minutes:02d}min {secondes:02d}s")