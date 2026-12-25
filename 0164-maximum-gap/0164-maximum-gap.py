
class Solution:
    def maximumGap(self, nums: List[int]) -> int:

        n = len(nums)

        if n < 2:
            return 0

        min_num = min(nums)
        max_num = max(nums)

        if min_num == max_num:
            return 0

        # Calculate bucket size
        bucket_size = max(1, (max_num - min_num) // (n - 1))

        # Calculate number of buckets
        bucket_count = (max_num - min_num) // bucket_size + 1

        # Create buckets: [minimum, maximum]
        buckets = [
            [float('inf'), float('-inf')]
            for _ in range(bucket_count)
        ]

        # Distribute numbers into buckets
        for num in nums:

            index = (num - min_num) // bucket_size

            buckets[index][0] = min(buckets[index][0], num)
            buckets[index][1] = max(buckets[index][1], num)

        # Find maximum gap
        max_gap = 0
        previous_max = min_num

        for bucket_min, bucket_max in buckets:

            if bucket_min == float('inf'):
                continue

            gap = bucket_min - previous_max

            max_gap = max(max_gap, gap)

            previous_max = bucket_max

        return max_gap
