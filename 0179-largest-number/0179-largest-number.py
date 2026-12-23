from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums):

        # Convert integers into strings
        nums = list(map(str, nums))

        # Custom comparator
        def compare(a, b):
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            else:
                return 0

        # Custom sorting
        nums.sort(key=cmp_to_key(compare))

        # Join all elements
        result = ''.join(nums)

        # Handle leading zeros
        if result[0] == '0':
            return '0'

        return result