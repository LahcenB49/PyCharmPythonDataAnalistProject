
'''
# als het regent nemen we een paraplu mee en als de zon schijnt doen we een zonebril om.

weertype = input("Hoe is het weer nu:  ")
if weertype == "regen":
    print("Het regent, neem een paraplu mee ☂️")
elif weertype == "sneeuw":
    print("Het sneeuwt, trek laarzen aan 👢")
elif weertype == "hagel":
    print("Het hagel, pas op voor letsels 🤕")
elif weertype == "rukwinden":
    print("Hevige wind buiten, blijf binnen 🏠")
elif weertype == "bewolkt":
    print("Neem je voorzorgen en neem parablu of regen kleding mee!!")
elif weertype == "helder":
    print("Je kan gerust gaan wandelen zonder voorzorgen.")
elif weertype == "zonnig":  # let op: kleine letter, uniformiteit
    print("De zon schijnt, doe een zonnebril op 😎")
else:
    print("Weertype onbekend, kijk naar buiten 😉")

from http.cookiejar import uppercase_escaped_char
from string import capwords


#Als de hond komt gaan we lopen, als de kat komt geven we die te eten

welk_dier_komt = input("Welk dier komt: ")
if welk_dier_komt == ("hond"):
    print("Rennen de hond komt achter ons aan")
else:
    print("De kat is daar, geef hem te eten")

'

#Herhaling / lussen (loops)
for i in range (10):
    print("Herhaling nummer: ", i)


for letter in range (5):
    print("Herhaling letter: ", letter, "Stap")


#While lus

n = 50
while n > 10: # stop als het gegeven getal hier is bereikt
    print(n)
    n -= 10  #getaal hier geeft de te nemen stappen
print("Klaar,", + n , "bereikt")
'''

#Functies vragen stellen en de antwoorden retourneren
def begroet(naam):
    print("Hallo, " + naam +"!")

def leeftijd(oud):
    print("Je bent, " + oud + "jaar oud!")

def vandaag(dag):
    print("Het is vandaag, " + dag, "de eerste werkdag van de week")

begroet(input("Hallo, Wat is je naam: "))
leeftijd(input("Hoe oud ben je: "))
vandaag(input("Welke dag is het vandaag! "))

