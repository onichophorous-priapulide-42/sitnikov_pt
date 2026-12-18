def print_codon(codon):
    result = codon
    if len(codon) == 3:
        if codon == "ATG":
            return result+" start"
        elif codon in ["TAA", "TAG", "TGA"]:
            return result+" stop"
        return result+" -"
    return ""

def print_codons(seq):
    result = ""
    for i in range(0, (len(seq)//3)*3, 3):
        codon = print_codon(seq[i:i + 3])
        result += f'{codon}\n'
    return result[:-1]

print(print_codons(input()))