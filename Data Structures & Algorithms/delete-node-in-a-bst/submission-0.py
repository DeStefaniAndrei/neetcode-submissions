'''
Need to find the key node, then remove it

if not root, return None
Remove method:

If the node.left is empty:
    return node.right

if the node.righ is empty:
    return node.left

(Works vice-versa, covers cases where there's 0 children, or just 1 child)

else:
    find the minimum value of the right subtree
    recursively replace that min value




'''

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
    
        if not root:
            return None

        if root.val < key:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:
            if not root.left:
                root = root.right
            elif not root.right:
                root = root.left
            else:
                min_node = self.minValueNode(root.right)
                root.val = min_node.val
                root.right = self.deleteNode(root.right, min_node.val)
        return root
    
    def minValueNode(self, root):
        while root and root.left:
            root = root.left
        
        return root
        

    
