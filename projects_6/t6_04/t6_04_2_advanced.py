label_arr = input().split()
length_arr = [int(x) for x in input().split()]
lldict = {}
for i in range(0, len(label_arr)):
    if length_arr[i] not in lldict:
        lldict[length_arr[i]] = [label_arr[i]]
    else:
        lldict[length_arr[i]].append(label_arr[i])
result = sorted(lldict.items())
print(result[0][0], end = " ")
for i in result[0][1]:
    print(i, end = " ")
