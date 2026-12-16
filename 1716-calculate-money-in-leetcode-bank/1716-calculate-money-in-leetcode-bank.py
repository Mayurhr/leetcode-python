class Solution:
    def totalMoney(self, n: int) -> int:
        total = monday = curr = 0
        for i in range(n):
            if i % 7 == 0:
                monday += 1
                curr = monday
            else:
                curr += 1
            total += curr
        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna