'''
I know for this problem I need fast and slow pointers
Traverse until fast and slow pointers meet
if they don't, then it's not a cycle, return null

Once they meet, create a new slow pointer at the head
traverse slow pointers until they meet
that node is where the cycle begins
return that node's index (tracked by a counter from the second slow pointer)

slow = head
fast = head
whilse slow and fast.next:

I was wrong. you need to pass the list node, not its index
'''


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break

        if not fast or not fast.next:
            return None
        
        slow2 = head
        print(slow.val)
        print(slow2.val)
        while slow != slow2:
            slow = slow.next
            slow2 = slow2.next
        
        return slow
