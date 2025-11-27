# MostFrequent2.py  (version avec count)

L = [2, 7, 5, 7, 6, 7, 2, 1, 6, 2, 7]

elem_max = L[0]
freq_max = 0

for x in L:
    freq = L.count(x)   # fréquence de x dans la liste
    if freq > freq_max:
        freq_max = freq
        elem_max = x

print("Le nombre le plus frequent dans la liste est le :", elem_max, "(", freq_max, "x )")
