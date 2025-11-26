x = float(input("donnez l'heure de début de la location (en entier):"))
y = float(input("donnez l'heure de fin de la location (en entier):"))

while x > 24 or x < 0 :
    x = float(input("Les heures doivent être comprises entre 0 et 24:"))

while y > 24 or y < 0:
    y = float(input("Les heures doivent être comprises entre 0 et 24:"))

while x == y:
    print("Attention ! l'heure de fin est identique à l'heure de début.")
    x = float(input("donnez l'heure de début de la location (en entier):"))
    y = float(input("donnez l'heure de fin de la location (en entier):"))

while x > y :
    print("Attention ! le début de la location est après la fin ... ")
    x = float(input("donnez l'heure de début de la location (en entier):"))
    y = float(input("donnez l'heure de fin de la location (en entier):"))

tarif_de_nuit = 1
tarif_de_jour = 2

jour = 7, 8, 9 ,10, 11, 12, 13, 14, 15, 16, 17
nuit = 0, 1, 2, 3, 4, 5, 6, 18, 19, 20, 21, 22, 23, 24

cn = y - x + 1

for num in range(int(x), int(y)):
h