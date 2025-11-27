# MostFrequent.py  (version sans count)

L = [2, 7, 5, 7, 6, 7, 2, 1, 6, 2, 7]   # tu peux changer la liste

elem_max = L[0]
freq_max = 0

for i in range(len(L)):
    x = L[i]
    freq = 0
    for j in range(len(L)):
        if L[j] == x:
            freq += 1

    if freq > freq_max:
        freq_max = freq
        elem_max = x

print("Le nombre le plus frequent dans la liste est le :", elem_max, "(", freq_max, "x )")
