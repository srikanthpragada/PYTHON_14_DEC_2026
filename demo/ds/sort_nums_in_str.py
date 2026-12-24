data = "10,9,50,55,3,20"
nums = []
for v in data.split(","):
    nums.append(int(v))

nums.sort()

for n in nums:
    print(n, end=' ')
