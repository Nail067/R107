# MostFrequent.py  (version sans count)

L = [2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7, 6,2, 55, 7, 55, 36, 7, 21, 56, 55, 3, 7] # tu peux changer la liste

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
