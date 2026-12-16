'''
stack: FIFO

push and pop and peek

parentheses list

for char in string:
if it's closing parenthesis: push
if it's an opening parenthesis: 
- Compare with parentheses_stack[0]
- if it's the same bracket type:
- pop
- else:
- return false (no need to push as we know parentheses are not valid)

pop
if after looping a string the stack is empty, return true
otherwise false

time complexity O(n)
memory complexity O(n)

'''

class Solution:
    def isValid(self, s: str) -> bool:
        #revesing cause I did it the wrong way round below
        s = s[::-1]

        parentheses_stack = []
        opening_dict = {
            '(' : ')', 
            '{' : '}', 
            '[' : ']'
            }
        closing = [')', '}', ']']




        for c in s:
            if c in closing:
                parentheses_stack.append(c)
            
            if c in opening_dict:
                if parentheses_stack and opening_dict[c] == parentheses_stack[-1]:
                    parentheses_stack.pop()
                else:
                    return False
        
        if len(parentheses_stack) == 0:
            return True

        else:
            return False
