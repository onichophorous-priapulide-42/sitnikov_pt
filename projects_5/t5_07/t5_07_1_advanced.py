dna1 = input()
dna2 = input()
window = int(input())
win_arr_1 = [dna1[x: x+window] for x in range(len(dna1)-window+1)]
win_arr_2 = [dna2[x: x+window] for x in range(len(dna2)-window+1)]
print(sum([i == j for i in win_arr_1 for j in win_arr_2]))