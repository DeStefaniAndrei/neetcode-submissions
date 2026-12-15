'''
Space complexity O(1) solution:

set up L and R pointer for s

s = s.lower()
s = "".join(c for c in s if c.isalnum())

L = 0
R = len(s) - 1
whilst L <= R:
    if s[L] == s[R]:
        s[L]++
        s[R]--
    else:
        return False

return True
'''

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(c for c in s if c.isalnum())

        L = 0
        R = len(s) - 1

        while L <= R:
            if s[L] == s[R]:
                L += 1
                R -= 1
            else:
                return False
        print(s)
        return True
                