'''
This is BFS, tracking the levels, to determine sublist
iterative

ans = []

def BFS:
    use a queue
    initiate queue, add root inside(if it exists)

    while len(queue) > 0
        new_sublist = []
        for i in range len(queue):

            curr = queue pop
            new_sublist.append(curr)
            queue.append(curr.left)
            queue.append(curr.right)
        
        ans.append(new_sublist)




Time complexity O(n)
Mmeory complexity O(n)
'''



# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []

        def BFS(root):
            queue = deque()
            if root:
                queue.append(root)

            while len(queue) > 0:
                new_sublist = []

                for i in range (len(queue)):

                    curr = queue.popleft()
                    new_sublist.append(curr.val)
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
                ans.append(new_sublist)

        BFS(root)
        return ans
        