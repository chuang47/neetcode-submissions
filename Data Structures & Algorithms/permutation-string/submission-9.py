class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        counts = {}
        for s in s1:
            counts[s] = counts.get(s, 0) + 1
        
        l = 0
        r = len(s1)
        window = {}
        for i in range(l, r):
            window[s2[i]] = window.get(s2[i], 0) + 1

        while r < len(s2):
            
            if window == counts:
                return True
            print(window)

            window[s2[l]] -= 1
            if window[s2[l]] == 0: del window[s2[l]]

            window[s2[r]] = window.get(s2[r], 0) + 1

            r += 1
            l += 1
        
        return window == counts
