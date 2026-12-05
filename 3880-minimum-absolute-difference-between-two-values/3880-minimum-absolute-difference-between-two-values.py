class Solution:
    def minAbsoluteDifference(self, nums: list[int]) -> int:
        pos, ans = {}, float('inf')
        for i, x in enumerate(nums):
            if x:
                pos[x] = i
                if 3 - x in pos:
                    ans = min(ans, i - pos[3 - x])
        return -1 if ans == float('inf') else ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna