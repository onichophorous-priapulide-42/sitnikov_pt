from collections import defaultdict

name = input()
result = defaultdict(str)
read = ""
with open(name, encoding="utf-8") as file:
    for line in file:
        clean = line.strip()
        if clean.startswith(">"):
            read = clean[1:clean.find(" ")] if clean.find(" ") != -1 else clean[1:]
            tmp = result[read]
        else:
            clean = clean.upper()
            if read and len(clean) == clean.count("A")+clean.count("T")+clean.count("C")+clean.count("G"):
                result[read] += clean

with open("clean.fasta", "w", encoding="utf-8") as file:
    for i in result:
        file.write(f">{i}\n{result[i]}\n")

with open("run.log", "a", encoding="utf-8") as file:
    file.write(f"{name}\t{len(result)}\n")