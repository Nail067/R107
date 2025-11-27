# Scalaire.py

nMax = 10

n = int(input(f"Quelle est la taille de vos vecteurs [entre 1 et {nMax}] ? "))

while n < 1 or n > nMax:
    print("Erreur : la taille doit être comprise entre 1 et", nMax)
    n = int(input(f"Quelle est la taille de vos vecteurs [entre 1 et {nMax}] ? "))

v1 = []
v2 = []

print("\nSaisie du premier vecteur :")
for i in range(n):
    valeur = int(input(f"v1[{i}] = "))
    v1.append(valeur)

print("\nSaisie du second vecteur :")
for i in range(n):
    valeur = int(input(f"v2[{i}] = "))
    v2.append(valeur)

produit_scalaire = 0
for i in range(n):
    produit_scalaire += v1[i] * v2[i]

print(f"\nLe produit scalaire de v1 par v2 vaut {float(produit_scalaire)}")
