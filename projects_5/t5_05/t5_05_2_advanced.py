dna1 = input()[::-1]
dna2 = input()[::-1]
different = 0
for nuc1, nuc2 in zip(dna1, dna2):
    if nuc1 != nuc2:
        different += 1
print(different)