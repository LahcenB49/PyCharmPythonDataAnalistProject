'''
naam = input("Voer je naam in: ")
leeftijd = int(input("Voer je leeftijd in: "))
prijs = float(input("Voer de prijs in: "))
Leeftijd = str(input("Voer je leeftijd in: "))

def vraag_naam() -> str:
    return str(input("Voer je naam in: "))

print(vraag_naam())



def begroet(naam, leeftijd):
    print(f"Hallo {naam}, je bent {leeftijd} jaar oud!")

gegevens = {"naam": "Sanne", "leeftijd": 25}

begroet(**gegevens)


def begroet(naam, leeftijd):
    print(f"Hallo {naam}, je bent {leeftijd} jaar oud!")

gegevens = {
    "naam": input("naam: "),
    "leeftijd": input("leeftijd: ")
}

begroet(**gegevens)


def info(**kwargs):
    print(kwargs)

info(naam="Ali", leeftijd=30, stad="Amsterdam")


import random
getal = random.randint(11, 55)
print(getal)

steden = ["as", "maasiek", "genk", "hasselt", "kinrooi", "beringen", "houthallen"]
random.shuffle(steden)
print(steden)
'''
import random

getal = random.randint(1, 10)
gok = int(input("Raad het getal tussen 1 en 10: "))

if gok == getal:
    print("Goed geraden!")
else:
    print(f"Fout! Het getal was {getal}")
