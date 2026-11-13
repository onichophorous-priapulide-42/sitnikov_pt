dna_1 = input()
dna_2 = input()
tranz = 0
trans = 0
for i in range(0, len(dna_1)):
    if dna_1[i] == "N" or dna_2[i] == "N":
        continue
    else:
        dif = set([dna_1[i], dna_2[i]])
        if dif == {"A","G"} or dif == {"C", "T"}:
            tranz += 1
        elif dna_1[i] != dna_2[i]:
            trans += 1
if trans > 0:
    print(round(tranz/trans, 2))
else:
    print("NA")
