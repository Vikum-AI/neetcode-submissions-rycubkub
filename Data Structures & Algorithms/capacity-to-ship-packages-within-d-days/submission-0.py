class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def canShip(bound):
            res = 1
            curSum = 0

            for i in range(len(weights)):
                curSum += weights[i]
                
                if curSum > bound:
                    curSum = weights[i]
                    res += 1

            return res <= days


        l = max(weights)
        r = sum(weights)

        res = -1

        while l <= r:
            m = (l + r) // 2

            if canShip(m):
                res = m
                r = m - 1
            else:
                l = m + 1

        return res

        



