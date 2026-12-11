from collections import Counter
first = Counter(input())
second = Counter(input())
result = first-second
if bool(result):
    for i in result:
        print(i+":"+str(result[i]), end = " ")
else:
    print("нет")