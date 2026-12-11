labels_arr = input().split()
length_arr = [int(x) for x in input().split()]
target = int(input())
pairer = dict(zip(labels_arr, length_arr))
result = []
for i in pairer:
    if pairer[i] == target:
        result.append(i)
for i in sorted(result):
    print(i, end=" ")
print()