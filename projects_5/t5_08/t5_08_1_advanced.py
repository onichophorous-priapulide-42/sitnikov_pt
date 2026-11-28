def dna_range(arr1, arr2):
    arr = []
    for k in range(4):
        arr.append(abs(arr1[k] - arr2[k]))
    return sum(arr)
length = int(input())
label_arr = []
dna_arr = []
for i in range(length):
    label_arr.append(input()[1:])
    dna_arr.append(input())
matrix_arr = [[dna.count(x) for x in "ACGT"] for dna in dna_arr]
mid_arr= [0, 0, 0, 0]
for i in range(length):
    for j in range(4):
        mid_arr[j] += matrix_arr[i][j]/length
for i in mid_arr:
    print(round(i, ndigits=2), end = " ")
print()
lmin = 100000
nmin = 0
for i in range(length):
    r = dna_range(matrix_arr[i], mid_arr)
    if r < lmin:
        lmin = r
        nmin = i
print(label_arr[nmin])