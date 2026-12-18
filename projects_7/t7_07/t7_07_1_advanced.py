def distance(first):
    length = len(first)
    count = 0
    for i in range(length):
        if first[i] != ethalon[i]:
            count += 1
    return count

ethalon = input()
num = int(input())
arr = []
for i in range(0, num):
    arr.append(input())
print(" ".join(sorted(arr, key=distance)))