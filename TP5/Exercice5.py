# Programme : ficheDePaye.py

# Saisie des données
heures = float(input("Entrez le nombre d'heures travaillées : "))
taux_horaire = float(input("Entrez le salaire horaire (en euros) : "))

# Calcul du salaire
if heures <= 160:
    salaire = heures * taux_horaire

elif heures <= 200:
    # 160h au taux normal
    salaire = 160 * taux_horaire
    # le reste (heures - 160) à +25%
    salaire += (heures - 160) * taux_horaire * 1.25

else:
    # 160h au taux normal
    salaire = 160 * taux_horaire
    # 40h (de 161 à 200) à +25%
    salaire += 40 * taux_horaire * 1.25
    # le reste (heures - 200) à +50%
    salaire += (heures - 200) * taux_horaire * 1.5

# Affichage du résultat
print(f"Le salaire de l'ouvrier est de {salaire:.2f} euros.")
