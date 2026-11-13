dna = input()
s = 1
for i in range(0, len(dna)-1):
    if dna[i] == dna[i+1]:
        s += 1
    else:
        print(dna[i]+str(s), end = "")
        s = 1
print(dna[-1]+str(s))