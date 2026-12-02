class Solution:
    def findMin(self, nums: List[int]) -> int:
        a, b = 0, len(nums) - 1

        while a < b:
            mid = a + (b - a) // 2

            if nums[mid] > nums[b]:
                a = mid + 1
            else:
                b = mid
        return nums[a]


