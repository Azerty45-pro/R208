import random

liste=[]
for index in range(10):
    liste.append(random.randint(1,100))

print(liste)

while True:
    try:
        index = int(input("Veuillez saisir un index : "))
        print(liste[index])
    except IndexError:
        print(f"ERREUR : L'index {index} est en dehors de la liste ([{-len(liste)}; {len(liste)-1}])")
    except ValueError:
        print (f"ERREUR: La valeur saisie doit être un nombre...")

    except ZeroDivisionError:
        print("ERREUR : division par zéro impossible, le second nombre ne peut pas être 0.")

    except Exception as e:
        print("ERREUR inattendue :", type(e), e)