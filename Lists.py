Dieren = ["kat", "hond","ezel","olifant","slang"]
'''
#Elementen toevoegen
Dieren.append("neushoren") #voegt een eleent toe aan het eind van de lijst
Dieren.insert(1,"zeehond")   # voegt een element in op plaats 1 in de lijst
print(Dieren)

#Elementen verwijderen
Dieren.pop(2)
print(Dieren)

Dieren.remove("hond")
print(Dieren)
'''

#De lijst doorlopen (loopen)

for dier in Dieren:
    print(dier)