class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        freq = Counter(answers)
        total = 0
        for x, count in freq.items():
            group_size = x + 1
            groups = (count + group_size - 1) // group_size
            total += groups * group_size
        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna