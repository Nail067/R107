fromage = 200.0

eau = 0.5

ail = 0.5

pain = 100.0

BASE=float(input("Entrez le nombre de personne(s) conviées à la fondue :"))

fromage = fromage * BASE

eau = eau * BASE

ail = ail * BASE

pain = pain * BASE

print("Pour faire une fondue fribourgeoise pour 3 personnes, il vous faut :")
print(f"-{fromage} gr de fromage")
print(f"-{eau} dcl d'eau")
print(f"-{ail} gousse(s) d'ail")
print(f"-{pain} gr de pain")



