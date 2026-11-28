arr = input().split()
once_met = []
repeated = []
flag = True
for i in range(len(arr)):
    if arr[i] in once_met and arr[i] not in repeated:
        print(arr[i], end = " ")
        repeated.append(arr[i])
        flag = False
    once_met.append(arr[i])
if flag:
    print("нет")