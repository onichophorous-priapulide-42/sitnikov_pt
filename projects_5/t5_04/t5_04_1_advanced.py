read1 = input().split()
read2 = input().split()
start1 = min(int(read1[1]), int(read1[2]))
start2 = min(int(read2[1]), int(read2[2]))
end1 = max(int(read1[1]), int(read1[2]))
end2 = max(int(read2[1]), int(read2[2]))
count = 0
for i in range(min(start1, start2), max(start2, end1)+1):
    if i >= max(start1, start2) and i <= min(end1, end2):
        count += 1
print(count)