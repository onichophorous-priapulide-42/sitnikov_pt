from collections import Counter
crude_dnas = input().split()
gc = [((Counter(i))["G"]+(Counter(i))["C"])/len(i) for i in crude_dnas]
flag = True
for i in range(0, len(gc)):
    if gc[i] >= 0.5:
        print(crude_dnas[i], end = " ")
        flag = False
if flag:
    print("нет")
