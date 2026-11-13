dec = int(input())
if dec == 0:
    print(0)
s = ""
while dec > 0:
    s += str(dec%2)
    dec //= 2
print(s[::-1])