arr = [int(i) for i in input().split(" ")]
s = arr[0]
s_max = arr[0]
for i in range(1, len(arr)):
    if s < 0:
        s = max(s, arr[i])
        s_max = max(s_max, s)
    else:
        s += arr[i]
        s_max = max(s_max, s)
print(s_max)