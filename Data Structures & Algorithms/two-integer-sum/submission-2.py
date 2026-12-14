'''
assume every input has [i] + [j] = target
Where i != j

possible to check every single combination: 
- time complexity O(n^2)


if instead you for n in nums:
    substract n from target
    traverse array until you either:
        - find right number
        - move on to second value, and try again

That would be TC O(n^2 1/2)
Still too slow
'''


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(0, len(nums)):
            sub_target = target - nums[i]
            for j in range(i + 1, len(nums)):
                if nums[j] == sub_target:
                    return [i, j]
                