'''
ideal solution: order list, fix an element and do 2 sum on the rest of the list




'''


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums.sort()

        for i in range (0, len(nums)-2):

            if i==0 or (i > 0 and nums[i] != nums[i-1]):
                target = -nums[i]
                l = i + 1
                r = len(nums) - 1

                while l < r:
                    if nums[l] + nums[r] > target:
                        r -= 1
                    elif nums[l] + nums[r] < target:
                        l += 1
                    else:
                        triplets.append([nums[i], nums[l], nums[r]])
                        l+=1
                        while nums[l] == nums[l - 1] and l < r:
                            l+=1
                        

        return triplets


