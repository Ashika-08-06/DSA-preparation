def max_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum

    left = 0

    for right in range(k, len(nums)):
        window_sum = window_sum - nums[left] + nums[right]
        left += 1

        max_sum = max(max_sum, window_sum)

    return max_sum


nums = [2, 5, 1, 8, 2, 9, 1]
k = 3

print(max_sum_subarray(nums, k))
