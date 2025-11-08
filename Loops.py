# Wat is een loop?
# Een loop (lus) zorgt ervoor dat je iets herhaaldelijk kunt uitvoeren in je code.
# In Python zijn er twee hoofdtypes loops:
      # 1. for-loop

      #🔹 Herhaalt iets voor elk item in een lijst, string, of andere herhaalbare structuur.

      #2. while-loop

      #🔹 Herhaalt iets zolang een bepaalde voorwaarde waar is.
'''
# For-loop
dieren = ["kat", "hond", "vis"] #dieren is een lijst met 3 items.

for dier in dieren: # De for-loop zegt: “Voor elk dier in de lijst dieren, voer deze code uit: print(dier)”.
    print(dier)

# for-loop met range()
# Je kunt een for-loop ook gebruiken om een bepaald aantal keren iets te doen:
for i in range(5): #Dit print de getallen van 0 tot 4 (niet 5!).
    print(i)

#while-loop
#Een while-loop blijft iets doen zolang een conditie waar is.
x = 0
while x < 5:
    print(x)
    x += 1 # Zolang x kleiner is dan 5, print x en verhoog x met 1.
           # Pas op: als je vergeet x += 1 te doen, loopt de lus voor altijd (oneindige lus).

##Oefeningen 1:
for i in range(1, 6):
    print("Herhaling nummer", i)

##Oefening 2:
getal = 1
while getal <= 3:
    print("Dit is getal:", getal)
    getal += 1
'''
#Wat kun je allemaal met loops doen?
#en loop is een krachtig hulpmiddel waarmee je herhaling in je programma’s beheerst, automatiseert en slim structureert.
#Hier zijn de belangrijkste dingen die je met loops kunt bereiken:
'''
#1. ✅ Herhalen van acties
   #Bijvoorbeeld: een bericht 10 keer afdrukken.

for i in range(10):
    print("Hallo!")

#2. ✅ Door een lijst (of string) lopen
   #Je kunt elk element in een lijst of elk teken in een string verwerken:
namen = ["Jan", "Piet", "Klaas"]
for naam in namen:
    print("Welkom,", naam)

spelers = ["Klaas", "peter", "johan", "koen", "mario"]
for speler in spelers:
    print(speler)
'''
# 3. ✅ Iets optellen of berekenen (accumulatie)
# Bijvoorbeeld: de som van alle getallen in een lijst berekenen:
getallen = [3, 7, 9, 12]
gezocht = int(input("Geef het getal in dat je zoekt: "))

gevonden = False
for getal in getallen:
    if getal == gezocht:
        gevonden = True
        break

if gevonden:
        print("Gevonden!, en staat in de lijst.")
else:
        print("Niet in lijst")
