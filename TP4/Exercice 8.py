dic1 = {}
dic1["firstname"] = input("Prenom : ")
dic1["name"] = input("Nom : ")
dic1["promo"] = input("Promo : ")
dic1["group"] = input("Groupe de TP : ")

print("\nVotre nom est '", dic1['name'],
      "', prenom est '", dic1['firstname'],
      "', vous faites partie de la promo '", dic1['promo'],
      "' et votre groupe est '", dic1['group'], "'", sep="")

print("\nLes clés du dictionnaire sont :")
for k in dic1.keys():
    print("-", k)

print("\nLes valeurs du dictionnaire sont :")
for v in dic1.values():
    print("-", v)

print("\nLes tuplets du dictionnaire sont :")
for item in dic1.items():
    print("-", item)

print("\n--- Saisie de la deuxieme personne ---")
dic2 = {}
dic2["firstname"] = input("Prenom : ")
dic2["name"] = input("Nom : ")
dic2["promo"] = input("Promo : ")
dic2["group"] = input("Groupe de TP : ")

id1 = input("\nIdentifiant (id) de la premiere personne : ")
id2 = input("Identifiant (id) de la deuxieme personne : ")

binome = {
    id1: dic1,
    id2: dic2
}

print("\nLes étudiants formants le binôme sont :")
for etu in binome.values():
    print(f"- L'étudiant {etu['name']} {etu['firstname']} du groupe {etu['group']}")
