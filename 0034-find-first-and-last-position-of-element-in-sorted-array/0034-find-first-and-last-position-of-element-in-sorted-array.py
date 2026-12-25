
class Solution:

    def lowerBound(self, nums, target):
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2

            if nums[mid] >= target:
                right = mid
            else:
                left = mid + 1

        return left

    def upperBound(self, nums, target):
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > target:
                right = mid
            else:
                left = mid + 1

        return left

    def searchRange(self, nums, target):

        first = self.lowerBound(nums, target)

        # Target does not exist
        if first == len(nums) or nums[first] != target:
            return [-1, -1]

        last = self.upperBound(nums, target) - 1

        return [first, last]
