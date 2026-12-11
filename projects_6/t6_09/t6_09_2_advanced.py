ethalon = input()
k = int(input())
arr = input().split()
result = []
for i in arr:
    kmer_eth = set()
    for start in range(len(ethalon) - k + 1):
        kmer_eth.add(ethalon[start:start + k])
    kmer_i = set()
    for start in range(len(i) - k + 1):
        kmer_i.add(i[start:start + k])
    if len(kmer_eth & kmer_i) / len(kmer_eth | kmer_i) >= 0.5:
        result.append(i)
if len(result):
    for i in result:
        print(i, end = " ")
else:
    print("нет")
