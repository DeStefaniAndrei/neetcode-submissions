'''
convert s to lower case alphanumeric

reversed = empty
reversing:
for i in range (0, len(s)):
    reversed += s[-i].    -i so you're writing s from end to start

if s == reversed:
    return True
else:
    return False

space complexity O(n), n being the string length, for the reversed variable
time complexity O(n), because you iterate through every char
'''


class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = "".join(c for c in s if c.isalnum())
        
        reversed = ""
        # can assume s is always at least len 1, so empty edge case is covered
        for i in range (1, len(s)+1):
            reversed += s[-i]

        if s == reversed:
            return True
        else:
            return False
