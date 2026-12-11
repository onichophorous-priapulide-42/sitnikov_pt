encounter = input().split()
counter = {}
for i in encounter:
    if "." not in i:
        i = int(float(i))
    else:
        i = float(i)
    if i in counter:
        counter[i] += 1
    else:
        counter[i] = 1
print(counter)