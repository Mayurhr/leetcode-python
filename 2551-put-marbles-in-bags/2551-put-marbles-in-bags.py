class Solution:
    def putMarbles(self, weights: list[int], k: int) -> int:
        pairs = []
        for i in range(len(weights) - 1):
            pairs.append(weights[i] + weights[i + 1])
        pairs.sort()
        ans = 0
        n = len(pairs)
        for i in range(k - 1):
            ans += pairs[n - 1 - i] - pairs[i]
        return ans