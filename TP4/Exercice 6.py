tab = [5, 2, 4, 8, 1, 3]
print(tab)

n = len(tab)

for i in range(n):
    min_i = i
    for j in range(i + 1, n):
        if tab[j] < tab[min_i]:
            min_i = j
    tab[i], tab[min_i] = tab[min_i], tab[i]
    print(tab)
