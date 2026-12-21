from _heapq import heapify
'''
list of weight of stones

Every step, pick 2 heaviest stones, x y, where x <= y
If they're equal:
    Destroy both

If x < y:
    y = y - x
    x is destroyed

Do this until there's max 1 stone left
Return that or 0

Seems like a max heap

For every iteration you can make a max heap of size 2 from the list, and remove the 2 stones from the list
Execute the smashing,
append the result to the list
heapify again

So this would run for every item in the list, and for every item it would take O(n) time to heapify, and Log 2 to smashing
Time complexity O(n (n Log 2)) ->  O(n^2)

Memory complexity O(n) for the heap


Actually I'm wrong, you would have a minheap, so you can pop the smaller stones until you have the biggest ones left. Meaning x = minheap[0], y = minheap[1]

'''


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        while len(stones) > 1:
            minheap, k = stones, 2
            stones = [] #empty so all the smaller values are re-added as they are popped
            heapq.heapify(minheap) 
            while len(minheap) > k:
                stones.append(heapq.heappop(minheap))
            
            #Now minheap is size 2, with stone x at minheap[0], y at minheap[1]
            x = minheap[0]
            y = minheap[1]
            if x == y:
                continue
            elif x < y:
                stones.append(y - x)

            
            
        if not len(stones):
            return 0
        else:
            
            return stones[0]