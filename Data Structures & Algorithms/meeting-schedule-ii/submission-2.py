"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
            
        intervals.sort(key=lambda i: (i.start, i.end))
        
        min_heap = [intervals[0].end]
        heapq.heapify(min_heap)

        count = 1

        for i in range(len(intervals) - 1):
            if intervals[i+1].start < intervals[i].end:
                if min_heap and min_heap[0] <= intervals[i+1].start:
                    heapq.heappop(min_heap)
                else:
                    count += 1

            heapq.heappush(min_heap, intervals[i+1].end)

        return count
                

