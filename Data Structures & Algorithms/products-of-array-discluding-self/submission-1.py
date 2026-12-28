'''
1)
create prefix and postfix array
o(2n) -> O(n)
then calculate prefix[i-1] * prefix[i+1] for each num, and add to output
O(n)

O(n) + O(n) -> O(n)


'''

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = [1] * (len(nums))
        prefix_nums = [nums[0]] * (len(nums))
        postfix_nums = [nums[-1]] * (len(nums))

        #calculate prefix array
        for i in range(1, len(nums)):
            prefix_nums[i] = prefix_nums[i - 1] * nums[i]

        #calculate postfix array
        for i in range(len(nums) - 2, -1, -1):
            postfix_nums[i] = postfix_nums[i+1] * nums[i]


        #calculate output
        #int values for which ints in arrays to multiply. Set to 1 by diffult in case of overflow
        
        for i in range(len(nums)):
            l = 1
            r = 1

            if i > 0:
                l = prefix_nums[i-1]
            if i + 1 < len(nums):
                r = postfix_nums[i+1]
            
            res[i] = l * r

        return res
            
