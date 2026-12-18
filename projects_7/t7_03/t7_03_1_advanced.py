def common_start(first, second):
    for j in range(min(len(first), len(second)), 0, -1):
        if first[:j] == second[:j]:
            return first[:j]
    return "-"

num = int(input())
result = input()
for i in range(num-1):
    tmp = input()
    result = common_start(tmp, result)
print(result)