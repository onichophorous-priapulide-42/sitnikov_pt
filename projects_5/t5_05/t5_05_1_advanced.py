dna = input()
length = len(dna)
quality_arr = [int(x) for x in input().split()][::-1]
worst_quality = int(input())
deleted = 0
for i in range(length):
    if quality_arr[i] >= worst_quality:
        break
    else:
        length -= 1
        deleted += 1
if length == 0:
    print(f'пусто\n{deleted}')
else:
    print(f'{dna[:length]}\n{deleted}')