minutes_total = int(input("Entrez le nombre de minutes écoulées depuis le début du mois : "))

jour = minutes_total // 1440 + 1

reste = minutes_total % 1440

heure = reste // 60

minute = reste % 60

print(f"Jour du mois : {jour}")