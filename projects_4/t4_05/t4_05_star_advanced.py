dna = input()
w = int(input())
g = dna[:w].count('G')
c = dna[:w].count('C')
s = 0
if g == c:
    s += 1
for i in range(1, len(dna)-w+1):
    if dna[i-1] == "G": g-=1
    if dna[i-1] == "C": c-=1
    if dna[i+w-1] == "G": g+=1
    if dna[i+w-1] == "C": c+=1
    if g == c:
        s += 1
print(s)