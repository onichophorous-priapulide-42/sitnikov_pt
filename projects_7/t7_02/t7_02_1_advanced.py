def print_kmers(seq, k=3, step=1):
    length = len(seq)
    if length < k:
        return "-"
    result = ""
    for j in range(0, length - k + 1, step):
        result += seq[j:j+k] + " "
    return result

dna = input()
parameters_num = int(input())
if parameters_num == 2:
    for i in range(0, parameters_num):
        parameter = input()
        if parameter[:4] == "step":
            step = int(parameter[5:])
        else:
            k = int(parameter[2:])
    print(print_kmers(dna, k, step))
elif parameters_num == 1:
    parameter = input()
    if parameter[:4] == "step":
        step = int(parameter[5:])
        print(print_kmers(dna, step=step))
    else:
        k = int(parameter[2:])
        print(print_kmers(dna, k=k))
else:
    print(print_kmers(dna))
