# Exercice 4 : Factorielle itérative

# saisie de n
n = int(input("Entrez un entier naturel n (>= 0) : "))
while n < 0:
    n = int(input("n doit être >= 0, recommencez : "))

# choix du type de boucle
print("Choisissez le type de boucle :")
print("1 - boucle for")
print("2 - boucle while")
choix = input("Votre choix (1 ou 2) : ")

while choix not in ("1", "2"):
    choix = input("Choix incorrect, tapez 1 (for) ou 2 (while) : ")

# cas particulier n = 0
if n == 0:
    print("0! = 1")
else:
    fact = 1

    if choix == "1":
        print("\nCalcul avec une boucle for :")
        for i in range(1, n + 1):
            fact *= i
            print(f"Après i = {i}, valeur partielle de la factorielle = {fact}")

    else:  # choix == "2"
        print("\nCalcul avec une boucle while :")
        i = 1
        while i <= n:
            fact *= i
            print(f"Après i = {i}, valeur partielle de la factorielle = {fact}")
            i += 1

    print(f"\nLa factorielle de {n} vaut {fact}")
