'''
Should be pretty easy

Set up a hash map

When setting, if it's not there already:
    you can add the key to the hashmap 
    add also the value, which is a list with value and timestamp

When getting, to keep TC at O(logn), you carry out binary search on the hash values of a key

have a res variable rather than directly return value so you can change it if it's not caught in the loop

'''


class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hashmap:
            self.hashmap[key] = []
        
        self.hashmap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.hashmap.get(key, [])

        l, r = 0, len(values) - 1
        while l <= r:
            mid = (l + r)//2
            if values[mid][1] <= timestamp:
                res = values[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        
        return res

        
