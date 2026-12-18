def find_shift(first, second):
    if len(first) == len(second):
        double = first*2
        length = len(second)
        for i in range(length):
            if second == double[i:i+length]:
                return True, min(i, length-i)
    return False, "нет"

first = input()
second = input()
print(find_shift(first, second)[1])