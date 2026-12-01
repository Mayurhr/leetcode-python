class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        common = set(nums1) & set(nums2)
        if common:
            return min(common)
        a, b = min(nums1), min(nums2)
        return min(a, b) * 10 + max(a, b)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna