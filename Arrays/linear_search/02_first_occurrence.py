def first_occurrence(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


nums = [5, 8, 2, 8, 10, 8]

print(first_occurrence(nums, 8))
