class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        counts1 = {}
        counts2 = {}

        for x in s:
            counts1[x] = counts1.get(x, 0) + 1
        for y in t:
            counts2[y] = counts2.get(y, 0) + 1
        
        return counts1 == counts2

        
        

