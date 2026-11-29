class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        res = []
        prev = intervals[0]

        for i in range(1, len(intervals)):
            if intervals[i][0] <= prev[1]:
                end = max(prev[1], intervals[i][1])
                prev = [prev[0], end]
                continue

            res.append(prev)
            prev = intervals[i]

        res.append(prev)
        return res 
            





