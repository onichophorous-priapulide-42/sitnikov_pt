dna = input()
l = len(dna)
for i in range(0, int(l/60)+1):
    if i*60 < l:
        print(i*60 + 1, end = " ")
        for j in range(0, 60, 10):
            print(dna[i*60 + j:i*60 + j + 10], end = " ")
        print()