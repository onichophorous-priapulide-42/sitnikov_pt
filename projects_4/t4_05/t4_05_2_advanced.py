dna = input().replace("N", "")
length = len(dna)
if length > 0:
    gc = 0
    value = {"C":1,"G":1, "S":1, "R":0.5, "Y":0.5, "K":0.5, "M":0.5,}
    for i in dna:
        if i in value:
            gc += value[i]
    print(round(100*gc/length, 1))
else:
    print(0.0)