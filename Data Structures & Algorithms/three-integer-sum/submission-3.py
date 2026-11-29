class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        toRet = []
        ns = sorted(nums)
        for i in range(len(nums)):
            if i > 0 and ns[i] == ns[i - 1]:
                continue
            target = -ns[i]
            a = i+1
            b = len(nums) - 1
            while a < b:
                if ns[a] + ns[b] < target:
                    a += 1
                elif ns[a] + ns[b] > target:
                    b -= 1
                else:
                    toRet.append([ns[i], ns[a], ns[b]])
                    a += 1
                    while a >= 0 and a < len(ns) and ns[a] == ns[a-1]:
                        a += 1
                    b -= 1
        return toRet


