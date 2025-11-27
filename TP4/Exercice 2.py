nombreEtudiants = int(input("Donnez le nombre d'etudiants : "))

moyenne = 0.0
notes = []

for i in range(nombreEtudiants):
    while True:
        note = float(input(f"Note etudiant {i} : "))
        if 0 <= note <= 20:
            break
        else:
            print("Erreur : la note doit être entre 0 et 20.")
    notes.append(note)

moyenne = sum(notes) / nombreEtudiants
print()
print("Moyenne de classe :", moyenne)

print("\nNuméro de l'Etudiant | note | ecart à la moyenne")
for i in range(nombreEtudiants):
    ecart = notes[i] - moyenne   # écart = note - moyenne
    print(f"{i} | {notes[i]:4.1f} | {ecart: .2f}")
