bases = "UCAG"
codons = []
for first in bases:
    for second in bases:
        for third in bases:
            codons.append(first + second + third)
amino_acids = ("FFLLSSSSYY**CC*W"
               "LLLLPPPPHHQQRRRR"
               "IIIMTTTTNNKKSSRR"
               "VVVVAAAADDEEGGGG")
code = dict(zip(codons, amino_acids))

rna = input()
result = ""
for i in range(0, len(rna), 3):
    if rna[i:i + 3] in codons:
        if code[rna[i:i + 3]] != "*":
            result += code[rna[i:i + 3]]
        else:
            break
    else:
        result += "?"
print(result)