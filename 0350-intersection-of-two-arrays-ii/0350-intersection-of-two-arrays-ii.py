class Solution:
    def intersect(self, nums1, nums2):
        result = []
        for i in nums1:
            if i in nums2:
                result.append(i)
                nums2.remove(i)
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna