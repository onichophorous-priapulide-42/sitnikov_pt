arr = input().split()
commands = input().split()
miss_count = 0
for i in commands:
    if i[0] == "+":
        arr.append(i[1:])
    elif i[0] == "-":
        if i[1:] in arr:
            arr.remove(i[1:])
        else:
            miss_count += 1
if not arr:
    print("нет")
else:
    for i in arr:
        print(i, end=" ")
    print()
print(miss_count)
