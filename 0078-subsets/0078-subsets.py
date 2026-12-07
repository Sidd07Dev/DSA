class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []

        def Solve(index, subset: list[int]):
            if index >= len(nums):
                result.append(subset.copy())
                return

            # Include current element
            subset.append(nums[index])
            Solve(index + 1, subset)

            # Backtrack
            subset.pop()

            # Exclude current element
            Solve(index + 1, subset)

        Solve(0, [])
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna