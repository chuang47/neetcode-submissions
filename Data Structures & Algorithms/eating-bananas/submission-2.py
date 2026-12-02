class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        a, b = 1, max(piles)
        best = b 
        while a <= b:
            m = a + (b - a) // 2
            if self.hours(piles, m) <= h:
                best = m 
                b = m - 1
            else:
                a = m + 1
        return best

    def hours(self, piles: List[int], m: int) -> int:
        return sum((p + m - 1) // m for p in piles)