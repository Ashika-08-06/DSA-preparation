def last_occurrence(nums, target):
    answer = -1

    for i in range(len(nums)):
        if nums[i] == target:
            answer = i

    return answer


nums = [5, 8, 2, 8, 10, 8]

print(last_occurrence(nums, 8))
