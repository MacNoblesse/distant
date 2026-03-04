def afficherAcceuil():
    print("Bienvenue dans la calculatrice !")
    print("1- Addition\n" \
    "      2- Soustraction\n" \
    "      3- Multiplication\n" \
    "      4- Division")
    choix = int (input("Quelle opération souhaitez-vous effectuer ?"))

    if choix == 1:
        Addition()
    elif choix == 2:
        Soustraire()
    elif choix == 3:
        Multiplier()
    elif choix == 4:
        Diviser()
    else:
        print("Entrez une operation valide")



def Addition():
    a = int (input("Entrez un nombre : "))
    b = int (input("Entrez un autre nombre : "))
    return a + b

def Soustraire():
    a = int (input("Entrez un nombre : "))
    b = int (input("Entrez un autre nombre : "))
    return a - b

def Multiplier():
    a = int (input("Entrez un nombre : "))
    b = int (input("Entrez un autre nombre : "))
    return a * b

def Diviser():
    a = int (input("Entrez un nombre : "))
    b = int (input("Entrez un autre nombre : "))
    return a / b

afficherAcceuil()