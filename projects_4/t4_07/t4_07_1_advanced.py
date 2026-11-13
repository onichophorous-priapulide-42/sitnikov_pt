dna = input()
disbalance = 0
l_min = 0

for i in range(0, 1):
    for j in range(i + 1, max(len(dna), 2)):
        loc_dsb = dna[i:j].count("G") - dna[i:j].count("C")
        if loc_dsb < disbalance:
            disbalance = loc_dsb
            l_min = j - i
        elif loc_dsb == disbalance:
            l_min = min(l_min, j - i)

print(l_min)