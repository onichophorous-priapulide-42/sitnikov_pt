from collections import defaultdict

name = input()
result = defaultdict(int)
read = ""
with open(name, encoding="utf-8") as file:
    for line in file:
        clean = line.strip()
        if clean.startswith(">"):
            read = clean[1:clean.find(" ")] if clean.find(" ") != -1 else clean[1:]
            result[read] = max(0, result[read])
        elif read and len(clean) == clean.count("A")+clean.count("T")+clean.count("C")+clean.count("G"):
            result[read] += len(clean)


for i in result:
    print(i, result[i])
