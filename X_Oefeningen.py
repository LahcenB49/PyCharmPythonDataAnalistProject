'''
#Een variabele copieren naar een nieuwe variable en de eerste varable uitbreiden
x = [1, 2, 3]
y = x.copy()
x.append(4)
print(y)

#Vierkantswortel van alle cijfers in een lijst.
numbers = [1, 2, 3, 4, 5]
squared_numbers = [num ** 2 for num in numbers]
print(squared_numbers)

#
a = ("p" *2) * 3
b = ("p" *3) * 2
print(a == b)


#
x = 10
y = 5
result = x +y * 2
print(result)


#Een code veroorzaakt een oneindige lus die voortdurend 1 afdrukt.
x = 1
while x <= 3:
    """Zolang x kleiner of gelijk is aan 3, wordt de lus uitgevoerd."""
    print(x, end=" ") #→ print 1 zonder nieuwe regel, gevolgd door een spatie.
else: #de else: wordt nooit bereikt, want de while-lus stopt niet.
    print(x)



#
i = 0
while i < 5: #→ voorwaarde i < 5 is waar
    """De while-lus loopt zolang i < 5 waar is."""
    print(i, end=" ") #→ print: 0 (de waarde  opgeslagen in i)
    i +=  1 # → i = 1
    if i == 3: #→ nee (want i is 2) → geen break
        break
else: #In Python hoort de else bij de while-lus, niet bij de if.
    """De else van een while wordt alleen uitgevoerd als de lus normaal eindigt
(dus niet door break).

👉 Omdat de lus gestopt is door een break, wordt het else-blok overgeslagen."""
    print(0)

#
x = (1, 2, 3) #Hier maken we een tuple aan met de waarden 1, 2, en 3.
x[0] = 10  #Hier proberen we het eerste element van de tuple te wijzigen.
"""Maar:
Tuples in Python zijn immutable (onveranderlijk).
Dat betekent dat je hun inhoud niet kunt wijzigen nadat ze zijn aangemaakt.

Dus x[0] = 10 is niet toegestaan."""
print(x)


#
x = 7
if x > 5: #Controleert of x groter is dan 5
    print(20)


#
myDict = {1: "a", 2: "b", 3: "c"}
myDict.pop(3) #Bij een dictionary moet steeds een index worden opgegeven bij een lege () krijgen we een foutmelding.
print(myDict)

#
if []: #De voorwaarde is een lege lijst: []
   """In Python wordt bij een if-statement de waarde in de voorwaarde geëvalueerd als True of False.

Python beschouwt sommige waarden automatisch als False — dit noemen we "falsy values"."""
    print("yes") #Dus de if-voorwaarde is niet waar, en de else wordt uitgevoerd.
else:
    print("no")

"""🔹 Falsy waarden in Python zijn o.a.:

False

None

0, 0.0, 0j

"" (lege string)

[] (lege lijst)

{} (lege dictionary)

set()

() (lege tuple)

Alles wat niet leeg of nul is, is True (“truthy”)."""

#

g = (i for i in range(3))
print(list(g), list(g))



#
aList = [5, 10, 15, 25]
print(aList[::-2])



#

"HELLO".lower()
print("HELLO".lower())

"hello world".capitalize()
print("HELLO WORLD".capitalize())

"hello".strip()
print("hello".strip())

#
a ="5"
b = "5"
print(a + b)

#
x = 5
y = 10
z = x > y or x and y
print(z)


#
list1 = [1, 2, 3, 4, 5]
print(5.0 in list1, end=" ") # In python is 5.0 hetzelfde als 5, dus True
print("5" in list1) # "5" is hier een string en geen intiger dus False
'''


