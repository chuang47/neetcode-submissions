class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        if not intervals:
            return []
        
        intervals.sort()
        res = [intervals[0]]
        ceil = intervals[0][1]
        ind = 0

        for i in range(1, len(intervals)):
            curr_interval = intervals[i]
            if curr_interval[0] <= ceil:
                ceil = max(ceil, curr_interval[1])
                res[ind][1] = ceil
            else:
                res.append(curr_interval)
                ind += 1
                ceil = curr_interval[1]
        return res

