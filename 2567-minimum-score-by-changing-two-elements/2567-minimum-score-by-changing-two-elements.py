class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        low_drop=nums[n-1] - nums[2]
        two_drop=nums[n-2] - nums[1]
        largest_two=nums[n-3] - nums[0]
        return min(low_drop,two_drop,largest_two)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna