arr = input().split()
start = int(input())
finish = int(input())
step = 1
if start > finish:
    step = -1

for i in range(start-1, finish-1+step, step):
    print(arr[i], end=' ')
