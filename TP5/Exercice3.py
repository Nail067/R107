# Programme : Palindrome.py

chaine = input("Entrez un mot ou une phrase : ")

# 1. Mise en minuscules
chaine = chaine.lower()

# 2. Retirer tous les caractères non alphabétiques
epuree = ""
for c in chaine:
    if c.isalpha():
        epuree += c

# 3. Vérifier si palindrome
inverse = epuree[::-1]

if epuree == inverse:
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")
