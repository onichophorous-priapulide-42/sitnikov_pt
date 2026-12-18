from collections import defaultdict
def add_read(read, group=None):
    if group == None:
        group = [read]
        return [read]
    group.append(read)
    return group

num = int(input())
result = defaultdict(list)
label = input()[1:]
read = input()
if read[0] != ">":
    result[label].append(add_read(read))
else:
    label = read[1:]
for i in range(num-2):
    read = input()
    if read[0] == ">":
        label = read[1:]
    else:
        add_read(read, result[label])

for i in result:
    print(i, len(result[i]))