# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        result = -1
        def inorder(node):
            if node is None:
                return -1
            nonlocal count,result
            inorder(node.left)
            count += 1
            if count == k:
                result = node.val
                return result  
            inorder(node.right)    
        inorder(root)     
        return result



            

