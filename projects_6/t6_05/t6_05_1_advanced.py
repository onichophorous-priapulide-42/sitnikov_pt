first_exp = input().split()
second_exp = input().split()
same = {i for i in first_exp + second_exp if i in first_exp and i in second_exp}
for i in sorted(same):
    print(i, end = " ")
print()
print(len(set(first_exp)) + len(set(second_exp)) - 2*len(same))