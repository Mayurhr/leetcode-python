class Solution:
    def climbStairs(self, n: int) -> int:
        a=b=1
        for i in range(n):
            c = a + b
            a,b = b,c
        return a

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna