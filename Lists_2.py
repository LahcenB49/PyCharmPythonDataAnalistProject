#Lijst = [] geordend en veranderlijk. Duplicaten OK
#Set = {} ongeordend en onveranderlijk, maar Toevoegen/Verwijderen OK. GEEN duplicaten
#Tuple = () geordend en onveranderlijk. Duplicaten OK. SNELLER

fruits = ["appel", "banana", "mango", "orange", "coconut"]


#for fruit in fruits:
#print(dir(fruits))
#print(help(fruits))
#print(sorted(fruits)) # geeft alles in de lijst galfabetisch esoorteert weer
#print(len(fruits)) # telt het aantal atributen in de lijst en geeft deze weeg
#print("appel" in fruits) # controleert of een object in de lijst zit en geeft waar of niet waar terug (True or False)
#fruits[0] = "pineapple" # veranderd object in index 0 in pineapple
#print(*fruits) # print fruits zonder tekens

#fruits.append("peach")#De append() functie is een ingebouwde methode om een enkel element aan het einde van een bestaande lijst toe te voegen
#fruits.remove("banana")#De append() functie is een ingebouwde methode om een enkel element van een bestaande lijst te verwijderen
#fruits.insert(1, "pineappel")#voegt een opbject in een bestande lijst toe op een gegeven index (plaats in de lijst)
#fruits.sort()#sorteert de lijst alfabetisch
#fruits.reverse()#keertt de lijst om
#fruits.clear()# een lijst lgen (alles verwijderen)
print(fruits.index("mango"))#index van een element opvragen
#for fruit in fruits:
#print(fruits)