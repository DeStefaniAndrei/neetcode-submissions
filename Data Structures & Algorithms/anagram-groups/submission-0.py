'''
Can have a hash map to store anagram as index, 
and separate sublists array index as value

for i in strs:
    order i
    if ordered_i is in hashmap:
        add i to sublists in that index
    if not:
        add ordered_i to hash map, with value as the 
        next sublists array index
        add i to sublists at that index


time complexity O(n)
Space complexity O(2n) = O(n)

Other solution would be:
For i in strs
    ordered_i
    for j in sublists
    ordered_j = order j[0]
    if ordered_i = ordered_j:
        sublists[j] add i
    else:
        sublists add [i]

Time complexity, still O(n) as you only have to check only once
each sublist. Maybe a bit more, but not O(n^2)


'''


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        sublists = []
        for i in strs:
            ordered_i = "".join(sorted(i))
            if ordered_i in hashmap:
                index = hashmap[ordered_i]
                sublists[index].append(i) 
            else:
                hashmap[ordered_i] = len(sublists)
                sublists.append([i])

        return sublists

        