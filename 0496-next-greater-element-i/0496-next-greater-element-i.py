class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        ans = []
        for x in nums1:
            idx = nums2.index(x)
            found = -1
            for j in range(idx + 1, len(nums2)):
                if nums2[j] > x:
                    found = nums2[j]
                    break  
            ans.append(found)
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna