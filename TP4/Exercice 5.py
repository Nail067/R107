# VerificationDate.py

date = input("Entrez une date au format jjmm12071923 aaaa : ")

if len(date) != 8 or not date.isdigit():
    print("Format incorrect : la date doit contenir exactement 8 chiffres (jjmmaaaa).")
else:
    # on extrait jour, mois, année
    jour = int(date[0:2])
    mois = int(date[2:4])
    annee = int(date[4:8])

    def est_bissextile(a):
        return (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0)

    if mois < 1 or mois > 12:
        print("Date incorrecte : le mois doit être compris entre 1 et 12.")
    else:
        # nombre de jours maxi par mois
        if mois in [1, 3, 5, 7, 8, 10, 12]:
            max_jour = 31
        elif mois in [4, 6, 9, 11]:
            max_jour = 30
        else:  # mois == 2
            if est_bissextile(annee):
                max_jour = 29
            else:
                max_jour = 28

        if jour < 1 or jour > max_jour:
            print("Date incorrecte : le jour doit être compris entre 1 et", max_jour)
        else:
            print("La date", f"{jour:02d}/{mois:02d}/{annee}", "est VALIDE.")
