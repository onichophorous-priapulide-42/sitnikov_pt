l = int(input())
count = 0
filled = l+1

while True:
    tmp = input()
    if tmp == "done":
        break
    flag = True
    filled += int(tmp)
    if filled > l:
        count += 1
        filled = int(tmp)

print(count)