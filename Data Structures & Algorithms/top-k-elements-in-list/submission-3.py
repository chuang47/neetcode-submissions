class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(list)
        for n in nums:
            count[n] = count.get(n, 0) + 1
        ordered = sorted(count, key=lambda x: count[x], reverse=True)

        return ordered[:k]