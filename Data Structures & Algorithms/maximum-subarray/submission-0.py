'''
find subarrray with highest sum

This is easy

Just do sliding window
Everytime the sum of a subarrat covering L and R pointers is negative, reset curr sum to 0 and shift L pointer to R position

Or even easier just keep track of the curr sum, you only need to return the sum, not the pointers


'''
# if there's a sublist of only negatives, how do we deal with that?
# set max_sum to negative infinity, every loop curr becomes only the most recent negative number, so eventually max_sum becomes it.

import math

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        max_sum, curr = -math.inf, 0
        

        for i in range(len(nums)):
            if curr < 0:
                curr = 0
            
            curr += nums[i]
            
            if curr > max_sum:
                max_sum = curr


        if max_sum == -math.inf:
            return
        else:
            return max_sum


