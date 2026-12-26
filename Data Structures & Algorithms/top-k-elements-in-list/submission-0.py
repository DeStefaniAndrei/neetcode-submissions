'''
You can use bucket sort to count the number of each int occuring

set index as i(count) meaning it's the count rather than the int
then the values is the numbers who have that index count

first make a hash map, key num and value occurences
then for each key, value pair:
    add num to i(value)



'''


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        hashmap = {

        }

        bucket_array = [[] for _ in range(len(nums) + 1)]

        res = []
        for i in nums:
            if i not in hashmap:
                hashmap[i] = 0
            
            hashmap[i] += 1
        
        for n, c in hashmap.items():
            bucket_array[c].append(n)
        
        counter = -1
        while len(res) < k:
            if bucket_array[counter] != []:
                res.append(bucket_array[counter].pop())             
                continue

            counter -= 1

        return res
            


        



