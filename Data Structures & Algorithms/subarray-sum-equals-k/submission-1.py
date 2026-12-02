class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curSum = 0
        prefixSum = defaultdict(int)

        res = 0
        prefixSum[0] = 1 


        for n in nums:
            curSum += n
            diff = curSum - k
            res += prefixSum[diff]

            prefixSum[curSum] += 1

        return res

            