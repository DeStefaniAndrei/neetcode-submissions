'''
Find kth largest number, from list of integer nums

it's kth largest number, not unique number

Maybe not sorted

You could order the list initially from biggest to smallest,
then when you add you resort it and return value in [k-1]

This would be time complexity O(n) addition, too slow

with a priority list (heap), you can keep the kth largest element at the top of the heap
But how?

Example:
        1
    2       3
  3   5    4

This wouldn't be ordered with kth element as root, rather as min heap

for 3rd largest:
    you can traverse the heap, storing values separately, but that is too slow

You know that if kth element is, let's say, 8, it can't be in the in the first 3 levels
however, if it's 6, you can't assume it's in the 6th position. In this case in the 6th position you have 4, which is the 5th largest, wait no, I did it wrong

But using a min heap is actually a good solution, as you can just travere backwards in the heap

you know that the biggest value is in the last level
you know that the kth biggest value is in the level after subtracting k-1 in the heap
eg. 5th biggest value, in the case above, would be 6-(5-1) = 2


After watching solution video:
minHeap with K largest integers
This allows you to find the Kth largest int immediately as it's the root of the heap



'''

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minHeap, self.k = nums, k
        heapq.heapify(self.minHeap)
        #converst list into a heap, o(n) time complexity
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)     
        return self.minHeap[0]



        
