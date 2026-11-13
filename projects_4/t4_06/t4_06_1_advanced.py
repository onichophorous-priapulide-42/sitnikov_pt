num = int(input())
biggest = 0
alm_biggest = 0
for i in range(num):
    tmp = int(input())
    if biggest < tmp: alm_biggest = biggest; biggest = tmp
    elif alm_biggest < tmp: alm_biggest = tmp
print(biggest, alm_biggest)
