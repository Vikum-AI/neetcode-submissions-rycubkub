class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)

        if len(self.large) > 0 and -self.small[0] > self.large[0]:
            node = heapq.heappop(self.small)
            heapq.heappush(self.large, -node)

        if len(self.small) > len(self.large) + 1:
            node = heapq.heappop(self.small)
            heapq.heappush(self.large, -node)
        
        if len(self.large) > len(self.small) + 1:
            node = heapq.heappop(self.large)
            heapq.heappush(self.small, -node)


    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]

        if len(self.large) > len(self.small):
            return self.large[0]

        return (-self.small[0] + self.large[0]) / 2       
        