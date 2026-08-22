nums = [2, 1, 5, 1, 3, 2]
k = 3
threshold = 7

window = 0

for i in range(k):
    window += nums[i]

count = 0

if window >= threshold:
    count += 1

for i in range(k, len(nums)):
    window -= nums[i-k]
    window += nums[i]

    if window >= threshold:
        count += 1

print(count)
