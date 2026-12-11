counts = {"A": 12, "T": 8, "G": 15, "C": 11}
command = [x.split(":") for x in input().split()]
for i in command:
    counts[i[0]] = int(i[1])
    if int(i[1]) == 0:
        del counts[i[0]]
print(counts)