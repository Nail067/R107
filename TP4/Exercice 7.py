binome = ("login1", "login2")   # remplace par vos vrais logins

print(f"L’étudiant {binome[0]} est en binome avec l’étudiant {binome[1]}")

nouveau_login = input("Nouveau login pour le second etudiant : ")

print("\nTentative de modification du second element du tuplet...")
try:
    binome[1] = nouveau_login
except TypeError as e:
    print("Erreur :", e)

print("\nTentative de suppression du second element avec del...")
try:
    del binome[1]
except TypeError as e:
    print("Erreur :", e)

troisieme_login = input("\nLogin du troisieme etudiant : ")
trinome = binome + (troisieme_login,)

print("Le nouveau tuplet (trinome) est :", trinome)
