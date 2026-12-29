'''
You have piles of bananas
you have h hours to eat them
You can choose how many bananas to eat in one hour.(Max 1 pile per hour)

h is always at least len(piles)

You can find biggest value in array,
then try with that, from 0 to that int, until you can find 
this would be a brute force. O(max_val * n)

With this solution you have to loop through all the numbers.
You already know the possible minimum is 1, and possible maximimum is max_val
you know that if you can eat all the bananas at k, you can also at any bigger value
So you can carry out a full binary search, keeping track of smallest possible k
this would reduce TC to O(log(max_val)n)

'''


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_val = max(piles)
    
        res = max_val
        l = 1
        r = max_val

        while l <= r:
            m = (l+r) // 2
            total_hours = 0

            for i in piles:
                total_hours += (i + m - 1)// m

            if total_hours <= h:
                if m < res:
                    res = m
                r = m - 1

            else:
                l = m + 1
            
                
        return res

