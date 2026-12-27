class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i:i[0])
        res = []
        res.append(intervals[0])
        for i in range(1, len(intervals)):
            start, end = intervals[i][0], intervals[i][1]
            recentEnd = res[-1][1]
            if start <= recentEnd:
                res[-1][1] = max(recentEnd, end)
            else:
                res.append(intervals[i])

        return res