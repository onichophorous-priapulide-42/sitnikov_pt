length = int(input())
label_arr = []
gc_arr = []
for i in range(length):
    tmp = input().split()
    label_arr.append(tmp[0])
    gc_arr.append((-tmp[1].count("G") - tmp[1].count("C"))/len(tmp[1]))
for i in sorted(zip(gc_arr, label_arr)):
    print(i[1], end = " ")