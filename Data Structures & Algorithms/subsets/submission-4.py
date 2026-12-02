class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        def dfs(i, order):
            if i >= len(nums):
                return

            order.append(nums[i])
            res.append(order.copy())
            
            dfs(i + 1, order)
            order.pop()
            dfs(i + 1, order)

        dfs(0, [])
        return res




        