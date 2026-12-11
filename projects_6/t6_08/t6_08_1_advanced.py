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
target = input()
code = dict(zip(codons, amino_acids))
for i in code:
   if code[i] == target:
       print(i, end = " ")
'''
target_index = []
for i in range(len(amino_acids)):
    if amino_acids[i] == target:
        target_index.append(i)
for i in range(len(target_index)):
    print(codons[target_index[i]], end = " ")
'''