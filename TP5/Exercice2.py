# Programme : Notes.py

notes = []
coeffs = []

# Saisie des 5 notes et coefficients
for i in range(1, 6):
    ligne = input(f"Veuillez entrer la note du module {i} et le coefficient correspondant : ")
    # On découpe la ligne sur l'espace
    morceaux = ligne.split(" ")

    # Conversion
    note = float(morceaux[0])
    coeff = int(morceaux[1])

    notes.append(note)
    coeffs.append(coeff)

# Calcul de la somme des coefficients
somme_coeffs = 0
for c in coeffs:
    somme_coeffs += c

# Calcul de la somme des notes pondérées
somme_ponderee = 0
for i in range(5):
    somme_ponderee += notes[i] * coeffs[i]

# Moyenne générale
moyenne = somme_ponderee / somme_coeffs

# Vérification qu'aucune note n’est inférieure à 8
aucune_note_inferieure_a_8 = True
for n in notes:
    if n < 8:
        aucune_note_inferieure_a_8 = False

# Affichage des résultats
print(f"Moyenne générale : {moyenne:.2f}")

if moyenne > 10 and aucune_note_inferieure_a_8:
    print("L'étudiant est admis.")
else:
    print("L'étudiant n'est pas admis.")
