'''
More efficient Solution


hashmap with index letter_list size 26, that represents the number of occurences of each letter in a string, hashmap value being the string itself

for string in strs:
    empty letter_list of size 26
    can assume all letters are lowercase, so no need for .lowercase
    for letter in string:
        letter_list[ord(letter)-ord("a")] += 1

    if letter_list in hashmap:
        hashmap[letter_list].append(string)

    else:
        hashmap[letter_list] = string

    return hashmap.values

'''

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for string in strs:
            letter_list = [0] * 26
            for letter in string:
                letter_list[ord(letter)-ord("a")] += 1
            
            hashmap[tuple(letter_list)].append(string)
            
        return list(hashmap.values())

