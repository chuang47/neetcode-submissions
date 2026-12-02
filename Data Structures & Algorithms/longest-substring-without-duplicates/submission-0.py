class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}                      # letter -> latest index seen
        a = 0                          # left edge of the window
        longest = 0
        for i, c in enumerate(s):
            if c in last:
                a = max(a, last[c] + 1)   # never move left backward
            last[c] = i
            longest = max(longest, i - a + 1)
        return longest