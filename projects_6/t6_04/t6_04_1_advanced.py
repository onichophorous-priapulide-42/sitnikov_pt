dna = input()
counter = {}
for i in dna:
    if i not in counter:
        counter[i] = 1
    else:
        counter[i] += 1
result = max(counter.values())
for i in counter:
    if counter[i] == result:
        print(i, result)
        break