'''
Hash map Solution

Hash map is a dic, key being the num value, 
and dic value being the num index

for n in nums:
    check if target - n is in hash map
    if it is, return index of n, and the dic value
    if not, add n to hash map and continue

'''


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {

        }

        for i in range(0, len(nums)):
            if target - nums[i] in hashmap:
                return [hashmap[target - nums[i]], i]
            else:
                hashmap[nums[i]] = i




