# Programme : monnaie.py

# Lecture de la somme
somme = int(input("Entrez une somme en euros (entier positif) : "))

# On garde la somme initiale pour l'affichage final
somme_initiale = somme

# Billets de 100
nb100 = somme // 100
somme = somme % 100

# Billets de 50
nb50 = somme // 50
somme = somme % 50

# Billets de 10
nb10 = somme // 10
somme = somme % 10

# Pièces de 2
nb2 = somme // 2
somme = somme % 2

# Pièces de 1
nb1 = somme  # ce qu'il reste forcément

# Affichage du résultat
print(f"{somme_initiale} euros, c'est donc {nb100} billets de 100, {nb50} de 50, "
      f"{nb10} de 10, {nb2} pièces de 2 et {nb1} pièce 1.")
