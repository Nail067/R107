# Entrée de la première personne
nom1 = input("Entrez le nom de la première personne : ")
prenom1 = input("Entrez le prénom de la première personne : ")

# Entrée de la deuxième personne
nom2 = input("Entrez le nom de la deuxième personne : ")
prenom2 = input("Entrez le prénom de la deuxième personne : ")

# Mise en forme "Prenom NOM"
p1 = prenom1.capitalize() + " " + nom1.upper()
p2 = prenom2.capitalize() + " " + nom2.upper()

# Construction d’une liste pour pouvoir trier
liste_personnes = [p1, p2]

# Tri alphabétique (lié au nom puisqu’il est en majuscules)
liste_personnes.sort()

# Affichage final
print(liste_personnes[0])
print(liste_personnes[1])
