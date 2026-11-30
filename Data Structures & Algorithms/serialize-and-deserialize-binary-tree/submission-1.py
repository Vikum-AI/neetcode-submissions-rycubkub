# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = ''
        count = 0

        if not root:
            return ''

        queue = deque()
        queue.append(root)
        
        while queue:
            node = queue.popleft()

            if node:
                if count != 0:
                    res += ','
                res += f'{node.val}'
                queue.append(node.left)
                queue.append(node.right)
            else:
                res += ',null'

            count += 1

        return res


    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data_list = data.split(',')

        count = 0
        root = TreeNode(val=data_list[0])

        queue = deque()
        queue.append((root, 0))

        while queue:
            count += 1
            node_count = pow(2, count - 1)
            
            for j in range(len(queue)):
                node, i = queue.popleft()
 
                if not node:
                    continue

                if len(data_list) > i + node_count + j:

                    node.left = TreeNode(data_list[i + node_count + j])
                    queue.append((node.left, i + node_count + j))

                if len(data_list) > i + node_count + j + 1:
                    node.right = TreeNode(data_list[i + node_count + 1 + j])
                    queue.append((node.right, i + node_count + 1 + j))


        return root




