dna = input()
start = int(input()) - 1
codone_arr = []
if len(dna)-start >= 3:
    for i in range(start, len(dna)-1, 3):
        codone_arr.append(dna[i:i+3])
    for i in codone_arr[::-1]:
        print(i)
else:
    print("NO")