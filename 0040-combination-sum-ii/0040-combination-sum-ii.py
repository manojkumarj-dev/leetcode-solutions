
class Solution:
    def combinationSum2(self, candidates, target):

        candidates.sort()

        result = []

        def backtrack(start, path, remaining):

            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):

                # Skip duplicates at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # No need to continue because array is sorted
                if candidates[i] > remaining:
                    break

                # Choose current element
                path.append(candidates[i])

                # Move to next index (element used only once)
                backtrack(i + 1, path, remaining - candidates[i])

                # Undo choice
                path.pop()

        backtrack(0, [], target)

        return result
