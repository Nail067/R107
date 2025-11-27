num = float(input("Entrez votre nombre : "))

multiplicateurs = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

resultats = []

for m in multiplicateurs:
    resultats.append(num * m)

for i, res in enumerate(resultats):
    print(num, "*", i, "=", round(res, 1))
