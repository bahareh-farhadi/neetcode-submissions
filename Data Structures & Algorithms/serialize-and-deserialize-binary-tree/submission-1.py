# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        queue = deque()
        queue.append(root)
        res = list()
        while queue:
            node = queue.popleft()
            if node is not None:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                res.append("None")
        res = ",".join(res)
        return res



        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        queue = list()
        for node_val in data:
            if node_val != "None":
                new_node = TreeNode(int(node_val))
                queue.append(new_node)
            else:
                queue.append(None)
        root = queue[0]
        index = 0
        next_index = 1
        while index < len(queue):
            node = queue[index]
            if node is None:
                index += 1
                continue
            
            node.left = queue[next_index]
            node.right = queue[next_index + 1]
            index += 1
            next_index += 2
        return root

        
