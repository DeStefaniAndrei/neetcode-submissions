# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

'''
2 pointers:
current and previous = head, None

while head.next != None
    next = current.next
    current.next = previous, as reversing means every node will point to the previous one
    previous = current
    current = next
    


    [0, next = 1] [1, next = 2] [2, next=3] [3, next=None]
    1) current = [0, next = 1], next = [1, next = 2], [0, next = 1] => [0, next = None] previous = [0, next = None], current = [1, next = 2]

    2) current = [1, next = 2], next = [2, next=3], [1, next = 2] => [1, next=0], previous = [1, next = 2], current = [2, next=3]

    Problem is that on last node, current hops to None through current = next
'''


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current, previous = head, None

        while current:
            next = current.next
            current.next = previous
            previous = current
            if next != None:
                current = next
            else:
                return current
