dna = input()
k = int(input())
length = len(dna)
max_c = 0
counter = 0
max_dna = dna[0:k]

for i in range(0, length - k + 1):
    for j in range(0, length - k + 1):
        if dna[i:i + k] == dna[j:j + k]:
            counter += 1
    if counter > max_c:
        max_c = counter
        max_dna = dna[i:i + k]
    counter = 0

print(max_dna, max_c)