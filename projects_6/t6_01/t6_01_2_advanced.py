protein = {"id": "P04637", "name": "p53", "length": 393, "organism": "Homo sapiens", "gene": "TP53"}
command = input().split()
missed = 0
for i in command:
    tmp = protein.get(i, -1)
    if tmp == -1:
        missed += 1
    else:
        print(tmp, end = " ")
print(f'\n{missed}')