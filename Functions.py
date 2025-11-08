'''
#Een funktie defenieren

def cube():  # we gebruiken "def" om een nieuwe functie te defenieren. / We geven het een naam. hier is dat "cube"
    new_value = 3 ** 3
    print(new_value)
    cube()
 '''
'''
#Finktie parameters

def cube(number): # "number" is hier de parameter
    result = number ** 3
    print(result)
cube(number=5)

# Waarden oproepen uit een funtie
def cube(number):
    return number ** 3
num = cube(4)
print(num)

# Docstrings
def cube(number):
    """Return the cube of a number""" # Dit is een docstring
    #Een docstring (afkorting van documentation string) is een stuk tekst dat in een functie, klasse of module staat en uitlegt wat die doet.
    return number ** 3
'''
'''
#Meerdere argumenten in een functie
def power(base, exponent):
    """Returnn the result of base raised tot the power of exponent""" # vertaald = Geef het resultaat van de basis verheven tot de macht van de exponent terug.
    return base ** exponent
print(power(2, 3))  # 2 tot de 3e macht
print(power(10, 3)) # 10 tot de 3e macht
print(power(10, 6)) # 1à tot de 6e macht
'''
'''
#Tupels uitpakken
numbers = (4,5, 6)
a, b, c = numbers
print(a, b, c)
print(a + b * c)

#Tuple elementen selecteren (bij index)
letters = ("x", "y","z")
print(letters[2])
'''
'''
#Meerdere waarden weergeven
def swap_powers(a, b):
    """Return a tuple with a raised to b, and b raised to a.""" #Geef een tuple terug met a tot de macht b en b tot de macht a.
    return (a ** b, b ** a)
result = swap_powers(2, 3)
print(result)
'''
'''
###🧩 Wat is een scope?

#Een scope is het gebied in je code waar een naam (zoals een variabele of functie) bekend en bruikbaar is.

#👉 Met andere woorden:

#De scope bepaalt waar in je programma je een variabele kunt zien en gebruiken.

x = 10  # dit is een globale variabele (globale scoop)

def my_function(): 
    y = 5  # dit is een lokale variabele (lokale scoop, werkt enkel binnen de functie)
    print(x)  # werkt (want x bestaat in de globale scope)
    print(y)  # werkt (want y bestaat binnen deze functie)

my_function()

print(x)  # werkt / print() is een ingebouwde scoop
print(y)  # fout! (y bestaat alleen binnen de functie)
'''
'''
#Globaal v lokaal scoop
def square(n):
    value = n ** 2
    print(value)
square(4)
'''
'''
#2e voorbeeld
num = 10  #dit is buiten de funktie
def square():
    n = 2
    print(num ** 2)
square()
print(num) #Deze verwijst naar num buiten de funktie
'''
'''
#3e voorbeeld
num = 2
def square(n):
    print(n * num)

square(5)

num = 4 #reasign global variable (global scope)
square(5)
'''
'''
#een globale variabele binnen een functie wijzigen
counter = 1
def increment():
    global counter
    counter += 1

increment()
print(counter)
'''
'''
#Geneste functies
#LEGB regel = Local, Enclosing, Global, Built-in. (volgorde van uitvoering)
def outer():
    x = "enclosed"
    def inner():
        print(x)
    inner()

outer()
'''

#2e
def process_numbers(a, b, c):
    #repeating code
    return (a*2, b*2, c*2)
print(process_numbers(1, 2, 3))

#----
def process_numbers(a, b, c):
    def process(n):
        return n *2
    print(process(a), process(b), process(c))

process_numbers(1, 2, 3)



