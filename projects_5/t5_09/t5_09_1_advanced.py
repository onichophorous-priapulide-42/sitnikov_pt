dna_arr = input().split()
cons = ["-" for x in range(len(dna_arr[0]))]
i = 0
for dna in zip(*dna_arr):
    count_arr = [dna.count(nuc) for nuc in "ACTG"]
    if sum(count_arr) == 0:
        cons[i] = "-"
    elif sum(count_arr) >= 0:
        if sum([x == max(count_arr) for x in count_arr]) != 1:
            cons[i] = "N"
        else:
            cons[i] = "ACTG"[count_arr.index(max(count_arr))]
    i += 1
for i in cons:
    print(i, end = "")