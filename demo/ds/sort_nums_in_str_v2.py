data = "10,9,50,55,3,20"
# Create a list using list comprehension
nums = [int(v) for v in data.split(",")]

nums.sort()

for n in nums:
    print(n, end=' ')
