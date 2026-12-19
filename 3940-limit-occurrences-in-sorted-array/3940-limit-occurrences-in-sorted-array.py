class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        res = []
        for x in nums:
            if len(res) < k or res[-k] != x:
                res.append(x)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna