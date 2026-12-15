'''
distinct integers nums
ascending order

target integers

find target in nums, else return -1
O(logn) time
binary search:

l and r pointers

l, r = 0, len(nums) - 1

while l <= r:
    midpoint = (l+r)//2

    if midpoint is value:
        return midpoint
    if midpoint is smaller:
        l = midpoint+1
    if midpoint is bigger than target:
        r = midpoint

return -1
    


'''


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            midpoint = (l+r)//2

            if nums[midpoint] == target:
                return midpoint
            elif nums[midpoint] < target:
                l = midpoint+1
            elif nums[midpoint] > target:
                r = midpoint-1

        return -1
                


            
