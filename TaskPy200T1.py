# Input list
nums = [10, 20, 20, 40, 30]

# --------MEAN
total = 0
count = 0

for num in nums:
    total += num
    count += 1

mean = total / count
print("Mean:", mean)


# --------- MEDIAN
# Step 1: Sort manually (Bubble Sort)

for i in range(len(nums)):
    for j in range(0, len(nums) - i - 1):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

n = len(nums)

if n % 2 == 0:
    median = (nums[n//2 - 1] + nums[n//2]) / 2
else:
    median = nums[n//2]

print("Median:", median)


# -------- MODE 
frequency = {}

for num in nums:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

max_count = 0
mode = None

for key in frequency:
    if frequency[key] > max_count:
        max_count = frequency[key]
        mode = key

print("Mode:", mode)