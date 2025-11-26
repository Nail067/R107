N = int(input("Entrez un entier N : "))

somme = 0
for i in range(N + 1):
    somme += i

print("La somme de 0 à", N, "vaut :", somme)

valeur = None

while valeur != 100:
    valeur = int(input("Entrez 100 pour terminer : "))

print("Merci, vous avez bien saisi 100.")

nb_inf_10 = 0
nb_10_15 = 0
nb_sup_ou_egal_15 = 0

for i in range(10):
    while True:
        x = float(input(f"Entrez la valeur n°{i+1} (entre 0 et 20) : "))
        if 0 <= x <= 20:
            break
        print("Valeur incorrecte, elle doit être entre 0 et 20.")

    if x < 10:
        nb_inf_10 += 1
    elif x < 15:
        nb_10_15 += 1
    else:
        nb_sup_ou_egal_15 += 1

print("Nombre de valeurs < 10 :", nb_inf_10)
print("Nombre de valeurs entre 10 et 15 :", nb_10_15)
print("Nombre de valeurs ≥ 15 :", nb_sup_ou_egal_15)

X = int(input("Entrez un nombre X (> 1) : "))

somme = 0
N = 0

while somme + N <= X:
    somme += N
    N += 1

print("Le plus grand N est :", N - 1)
print("La somme de 0 à", N - 1, "vaut :", somme)
