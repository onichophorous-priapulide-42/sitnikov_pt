crude = input().split()
sterile =crude.copy()[::-1]
for i in set(crude):
    sterile.remove(i)
sterile = sterile[::-1]
if bool(len(sterile)):
    for i in dict.fromkeys(sterile):
        print(i, end = " ")
else:
    print("нет")