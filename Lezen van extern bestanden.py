'''
filename = "OefenBestandPython.txt"

# Methode 1: proberen met utf-8, fallback naar latin-1
try:
    with open(filename, "r", encoding="utf-8") as f:
        regels = f.readlines()
except UnicodeDecodeError:
    with open(filename, "r", encoding="latin-1") as f:
        regels = f.readlines()

for i, regel in enumerate(regels, 1):
    print(f"Regel {i}: {regel.rstrip()}")
'''
'''
#Ingelezen document uitbreiden doo meer teks toe te voegen
filename = "OefenBestandPython.txt"
nieuwe_regel = "Nieuwe regel toegevoegd via Python, geweldig dat dit allemaal kan\n"

# Lees eerst om huidige inhoud niet te verliezen (optioneel)
with open(filename, "r", encoding="utf-8") as f:
    regels = f.readlines()

# Append nieuwe regel
regels.append(nieuwe_regel)

# Schrijf terug naar hetzelfde bestand
with open(filename, "w", encoding="utf-8") as f:
    f.writelines(regels)
'''
'''
#Toevoegen van een nieuwe regel met tekst
filename = "OefenBestandPython.txt"
nieuwe_regel = "Nieuwe regel toegevoegd via Python\n"

# Lees eerst om huidige inhoud niet te verliezen (optioneel)
with open(filename, "r", encoding="utf-8") as f:
    regels = f.readlines()

# Append nieuwe regel
regels.append(nieuwe_regel)

# Schrijf terug naar hetzelfde bestand
with open(filename, "w", encoding="utf-8") as f:
    f.writelines(regels)
'''

#Inhoud uitbreiden zonder de hele file te lezen (efficiënter voor grote bestanden)
#Gebruik append mode ("a") om enkel aan het eind toe te voegen.

filename = "OefenBestandPython.txt"
nieuwe_regel = "Nog een regel aan het eind.\n"

with open(filename, "a", encoding="utf-8") as f:
    f.write(nieuwe_regel)
