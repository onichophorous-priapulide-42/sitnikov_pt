dna = input()
min_len = int(input())
for i in range(0, len(dna)-min_len+1):
    if "N" not in dna[i:i+min_len]:
        print(i+1)
        exit()
print("NO")