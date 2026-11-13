motiv = input()
seq_dna = input()
num = 0
while seq_dna != "done":
    num += 1
    if "N" not in seq_dna and motiv in seq_dna:
        print(num)
        exit()
    seq_dna = input()
print(0)