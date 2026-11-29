# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        def find(subtree):
            if p.val < subtree.val and q.val > subtree.val:
                return subtree

            if p.val > subtree.val and q.val < subtree.val:
                return subtree

            if p.val == subtree.val or q.val == subtree.val:
                return subtree

            if p.val <= subtree.val and subtree.left:
                return find(subtree.left)

            if subtree.right:
                return find(subtree.right)

            return subtree


        print(root.val)

        return find(root)


            