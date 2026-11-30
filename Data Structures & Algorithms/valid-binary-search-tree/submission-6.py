# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def find(node, upper, lower):
            if not node:
                return True

            if node.val >= upper or node.val <= lower:
                return False

            return find(node.left, node.val, lower) and find(node.right, upper, node.val)

        return find(root, float('inf'), float('-inf'))

                


    