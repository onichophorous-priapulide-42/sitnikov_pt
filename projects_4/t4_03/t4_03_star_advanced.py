def super_rep(s):
    return s.replace("AT", "").replace("TA", "").replace("CG", "").replace("GC", "")

dna = input()
count = 0
while super_rep(dna) != dna:
    dna = super_rep(dna)
    count += 1
print(count)
if dna == "":
    print("-")
else:
    print(dna)
