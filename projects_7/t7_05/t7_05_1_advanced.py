def reverse_complement(seq):
    return seq[::-1].replace('T','#').replace("A","T").replace("#", "A").replace("G", "#").replace("C", "G").replace("#","C")

def find_motif(seq, motif):
    result = []
    k = len(motif)
    for i in range(len(seq) - k + 1):
        if seq[i:i+k] == motif:
            result.append(str(i + 1))
    return result if result else ["-"]

seq = input()
motif = input()
print(" ".join(find_motif(seq, motif)))
print(" ".join(find_motif(seq, reverse_complement(motif))))