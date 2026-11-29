class Solution:
    def maxArea(self, heights: List[int]) -> int:
        w = 0
        a = 0
        b = len(heights) - 1
        while a < b:
            if min(heights[a], heights[b]) * (b - a) > w:
                w = min(heights[a], heights[b]) * (b - a)
            if heights[a] > heights[b]:
                b -= 1
            else:
                a += 1
        return w