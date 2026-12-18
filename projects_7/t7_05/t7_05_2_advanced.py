def hamming(first, second):
    length = len(first)
    count = 0
    for i in range(length):
        if first[i] != second[i]:
            count += 1
    return count

def closest_pair(seqs):
    min_seq = [0, 0, 999999999999999999]
    for i in range(len(seqs)):
        for j in range(i+1, len(seqs)):
            if len(seqs[i]) == len(seqs[j]):
                tmp = hamming(seqs[i], seqs[j])
                if tmp < min_seq[2]:
                    min_seq = [i+1, j+1, tmp]
    return min_seq

num = int(input())
arr = []
for i in range(num):
    arr.append(input())
res = closest_pair(arr)
if res != [0, 0, 999999999999999999]:
    print(res[0], res[1], res[2])
else:
    print("нет")