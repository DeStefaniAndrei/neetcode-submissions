'''
inorder inorderTraversal
You 'touch' the bottom of the nodes

you do this by:
search left
print value
search right
'''


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        node_list = []

        def inorder(node):
            if not node:
                return
            
            inorder(node.left)
            node_list.append(node.val)
            inorder(node.right)
        
        inorder(root)
        return node_list
        