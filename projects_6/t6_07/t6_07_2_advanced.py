from collections import Counter
dna = input()
count = Counter()
length = len(dna)
flag = True
for k in range(1, length + 1):
    for i in range(length - k + 1):
        if count[dna[i:i + k]] >= 1:
            flag = False
            break
        count[dna[i:i + k]] += 1
    if flag:
        print(k)
        exit()
    count = Counter()
    flag = True