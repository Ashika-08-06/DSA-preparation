class Solution:
    
    def firstOccurrence(self, nums, target):
        left = 0
        right = len(nums) - 1
        ans = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                ans = mid
                right = mid - 1

            elif target < nums[mid]:
                right = mid - 1

            else:
                left = mid + 1

        return ans
s = Solution()

nums = [1, 2, 2, 2, 3, 4]
target = 2

print(s.firstOccurrence(nums, target))