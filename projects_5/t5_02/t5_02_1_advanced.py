arr = input().split()
length = len(arr)
move = int(input()) % length
for i in range(length):
    print(arr[i - move], end = " ")