arr = sorted(list(map(len, input().split())))
length = len(arr)
if length%2 == 0:
    print((arr[length//2 - 1] + arr[length//2])/2)
else:
    print(arr[length//2])