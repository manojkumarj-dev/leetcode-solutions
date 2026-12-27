class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        result = []

        def backtrack(current, open_count, close_count):

            # Base condition
            if open_count == n and close_count == n:
                result.append(current)
                return

            # Choice 1: Add opening parenthesis
            if open_count < n:
                backtrack(current + "(", open_count + 1, close_count)

            # Choice 2: Add closing parenthesis
            if close_count < open_count:
                backtrack(current + ")", open_count, close_count + 1)

        backtrack("", 0, 0)

        return result
        