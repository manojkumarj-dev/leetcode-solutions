
class Solution:
    def combinationSum(self, candidates, target):

        result = []

        def backtrack(start, current, total):

            # Base case: target reached
            if total == target:
                result.append(current.copy())
                return

            # Explore candidates
            for i in range(start, len(candidates)):

                # Stop if sum exceeds target
                if total + candidates[i] > target: 
                    continue

                # Choose
                current.append(candidates[i])

                # Explore (same index allowed)
                backtrack(i, current, total + candidates[i])

                # Undo choice
                current.pop()

        backtrack(0, [], 0)

        return result
