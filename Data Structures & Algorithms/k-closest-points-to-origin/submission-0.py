class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hash_map = defaultdict(list)
        min_heap = []

        for x, y in points:
            distance = math.sqrt((0 - x) ** 2 + (0 - y) ** 2)
            hash_map[distance].append([x, y])

            heapq.heappush(min_heap, distance)

        res = []
        visit = set()

        for i in range(k):
            node = heapq.heappop(min_heap)
            if node not in visit:
                for arr in hash_map[node]:
                    res.append(arr)
                visit.add(node)

        return res




