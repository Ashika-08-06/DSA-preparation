def count_occurrences(nums, target):
    count = 0

    for x in nums:
        if x == target:
            count += 1

    return count


nums = [5, 8, 2, 8, 10, 8]

print(count_occurrences(nums, 8))
