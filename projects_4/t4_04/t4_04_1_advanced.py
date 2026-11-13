dna = input()
length = len(dna)
read = -1
for i in range(0, length):
    if dna[i:i+3] == "ATG":
        read = i
        break
s = int(read != -1)
if s > 0:
    read += 3
    while dna[read:read+3] not in ["TAA","TAG","TGA"]:
        read += 3
        s += 1
        if read >= length:
            print("NO")
            exit()
    print(s)
else:
    print("NO")