nums = [4, 9, 2, 7, 1]
major = nums[0]

for n in nums:
    if n > major:
        major = n

print(major)