def gc_windows(seq: str, size: int = 5, step: int = 1) -> list:
    """
    Return a list of guanine and cytozine nucleotids count in every window of given size.

    Just do windows in given step.
    If size is bigger than seq, returns ["нет"]
    """
    length = len(seq)
    result = []
    for i in range(0, int(((length - size)//step)*step + 1), step):
        result.append(seq[i:i + size].count("G")+seq[i:i+size].count("C"))
    return result if result else ["нет"]

seq = input()
pars = input().split()
result = gc_windows(seq, int(pars[0]), int(pars[1]))
if 'нет' in result:
    print("нет")
else:
    print(result.index(max(result))*int(pars[1])+1, max(result))