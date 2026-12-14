'''
collect letters from s, add to dictionary, key = letter, value = n. times character appears

same for t

Check 2 dictionaries against each other

time complexity O(s)+O(t)
memory complexity O(s)+O(t)
'''

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = defaultdict(int)

        t_dict = defaultdict(int)

        for i in s:
            s_dict[f"{i}"] += 1

        for i in t:
            t_dict[f"{i}"] += 1

        if s_dict == t_dict:
            return True
        else:
            return False
        