'''
Correct Solution

I didn't keep adding R in the case we found a repeating character
'''


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        char_set = set()
        total = 0

        for R in range(len(s)):
            while s[R] in char_set:
                char_set.remove(s[L])
                L += 1
            char_set.add(s[R])
            total = max(R-L + 1, total)
        
        return total