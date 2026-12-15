'''
array of integers called numbers
Sorted in increasing order

numbers[index1] + numbers[index2] = target

exactly 1 Solution

using L and R pointers:

L = 0
R = len(numbers) - 1
While L < R:
    if L + R > target:
        R -= 1
    if L + R < target:
        L += 1
    if L + R == target:
        return [L, R]
'''


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L = 0
        R =len(numbers) - 1
        while L < R :
            if numbers[L] + numbers[R] > target:
                R -= 1
            if numbers[L] + numbers[R] < target:
                L += 1
            if numbers[L] + numbers[R] == target:
                return [L + 1, R + 1]