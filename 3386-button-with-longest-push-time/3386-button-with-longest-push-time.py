class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        ans, max_t = events[0]
        for i in range(1, len(events)):
            idx, t = events[i]
            diff = t - events[i - 1][1]
            if diff > max_t or (diff == max_t and idx < ans):
                ans, max_t = idx, diff
        return ans