def reverse(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1


nums = [4, 7, 1, 9, 3]
reverse(nums)
print(nums)
