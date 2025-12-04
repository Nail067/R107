# Programme : chaine_wagon.py

# 1. Lecture de la chaîne
chaine = input("Entrez une phrase : ")

# On travaille en minuscules pour simplifier la détection de 'wagon'
chaine = chaine.lower()
mot = "wagon"

# --------------------------------------------------
# Fonction pour calculer la longueur d'une chaîne (sans len)
def longueur(s):
    cpt = 0
    for _ in s:
        cpt += 1
    return cpt

# --------------------------------------------------
# 1) Taille de la chaîne
taille = longueur(chaine)

# --------------------------------------------------
# 2) Pourcentage de voyelles (a, e, i, o, u, y)
voyelles = "aeiouy"
nb_voyelles = 0

for c in chaine:
    if c in voyelles:
        nb_voyelles += 1

if taille > 0:
    pourcentage_voyelles = nb_voyelles * 100 / taille
else:
    pourcentage_voyelles = 0

# --------------------------------------------------
# 3 & 4) Recherche de "wagon" dans la chaîne
taille_mot = longueur(mot)

premiere_position = -1
nb_occurrences = 0

# Parcours de tous les indices possibles de début
i = 0
while i <= taille - taille_mot:
    # Vérifier si à partir de i, on a "wagon"
    j = 0
    identique = True
    while j < taille_mot and identique:
        if chaine[i + j] != mot[j]:
            identique = False
        j += 1

    if identique:
        # On a trouvé une occurrence
        if premiere_position == -1:
            premiere_position = i
        nb_occurrences += 1
        # On avance d'au moins 1 pour compter aussi les occurrences qui se chevauchent
        # (utile si on avait des cas bizarres du genre "wagonwagon")
    i += 1

# --------------------------------------------------
# Affichages

print("Taille de la chaîne :", taille)
print(f"Nombre de voyelles : {nb_voyelles} ({pourcentage_voyelles:.2f} %)")

if premiere_position != -1:
    print("La chaîne 'wagon' est une sous-chaîne de la phrase.")
    print("Première occurrence à l'indice (en commençant à 0) :", premiere_position)
else:
    print("La chaîne 'wagon' n'apparaît pas dans la phrase.")

print("Nombre total d'occurrences de 'wagon' :", nb_occurrences)
