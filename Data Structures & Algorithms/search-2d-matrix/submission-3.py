class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for r in range(len(matrix)):
            if matrix[r][0] <= target and target <= matrix[r][-1] and self.bsearch(matrix[r], target):
                return True
        return False

    def bsearch(self, row: List[int], target) -> bool:
        l, h = 0, len(row) - 1
        while l <= h:
            mid = l + (h - l) // 2

            if target == row[mid]:
                return True
            elif target < row[mid]:
                h = mid - 1
            else:
                l = mid + 1
        return False
