compr_dna = input()
i = 0
while i < (len(compr_dna)):
    if compr_dna[i+1:i+3].isdigit():
        print(compr_dna[i] * int(compr_dna[i+1:i+3]), end="")
        i += 1
    elif compr_dna[i+1:i+2].isdigit():
        print(compr_dna[i] * int(compr_dna[i+1]), end="")
    i += 1