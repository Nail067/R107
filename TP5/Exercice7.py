import os.path
import datetime

# Saisie des noms de fichiers
fichier1 = input("Entrez le nom du premier fichier : ")
fichier2 = input("Entrez le nom du deuxième fichier : ")

# Vérification de l'existence des fichiers
existe1 = os.path.isfile(fichier1)
existe2 = os.path.isfile(fichier2)

if not existe1:
    print(f"Le fichier '{fichier1}' n'existe pas.")
if not existe2:
    print(f"Le fichier '{fichier2}' n'existe pas.")

# On ne continue que si les deux existent
if existe1 and existe2:
    # Taille des fichiers en octets
    taille1 = os.path.getsize(fichier1)
    taille2 = os.path.getsize(fichier2)

    print(f"Le fichier '{fichier1}' a une taille de {taille1} octets.")
    print(f"Le fichier '{fichier2}' a une taille de {taille2} octets.")

    # Dates de dernière modification (timestamp)
    mtime1 = os.path.getmtime(fichier1)
    mtime2 = os.path.getmtime(fichier2)

    # Conversion en date lisible
    date1 = datetime.datetime.fromtimestamp(mtime1)
    date2 = datetime.datetime.fromtimestamp(mtime2)

    # Affichage des dates
    print(f"Dernière modification de '{fichier1}' : {date1}")
    print(f"Dernière modification de '{fichier2}' : {date2}")

    # Comparaison pour savoir lequel est le plus récent
    if mtime1 > mtime2:
        print(f"Le fichier le plus récent est : '{fichier1}'.")
    elif mtime2 > mtime1:
        print(f"Le fichier le plus récent est : '{fichier2}'.")
    else:
        print("Les deux fichiers ont la même date de modification.")
