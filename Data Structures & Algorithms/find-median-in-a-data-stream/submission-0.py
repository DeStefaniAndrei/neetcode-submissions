'''
Andrei's thinking space:
To find median you can use a maxheap and minheap

Sorting from a stream through brute force would O(nLogn) for each value, meaning that total time complexity would be O(n^2Logn)
Time complexity O(1) to find median

Having 2 heaps would be time complexity O(logn) to sort each value from the stream
totaling to TC O(nLogn)
TC O(1) to find median, as you just find it at the head of heaps


init:
    maxheap, minheap,  = [], []
    heapq.heapify(maxheap)
    heapq.heapify(minheap)

Add to maxheap (convert value to negative first), which contains smaller values, for simplicity
then, if len(maxheap) > len(minheap) + 1:
    temp = maxheap.pop
    minheap.push(temp)
    
findMedian:
    if len(maxheap) == len(minheap).  this means it's even num of values, so median is the average of the 2 heads
        return (-maxheap[0]+minheap[0])/2
    else:  (here you can assume that on odd amount of values the median is always the head of the maxheap)
        return -maxheap[0]



'''

class MedianFinder:

    def __init__(self):
        self.maxheap, self.minheap,  = [], []
        heapq.heapify(self.maxheap)
        heapq.heapify(self.minheap)

    def addNum(self, num: int) -> None:
        heapq.heappush(self.maxheap, -num)

        #check if biggest maxheap value is bigger than smallest minheap value
        if self.minheap and -self.maxheap[0] > self.minheap[0]:
            temp = heapq.heappop(self.maxheap)
            temp = -temp
            heapq.heappush(self.maxheap, -(heapq.heappop(self.minheap)))
            heapq.heappush(self.minheap, temp)

        if len(self.maxheap) > len(self.minheap) + 1:
            temp = heapq.heappop(self.maxheap)
            temp = -temp #convert value back to positive
            heapq.heappush(self.minheap, temp)
        
 
    def findMedian(self) -> float:
        if len(self.maxheap) == len(self.minheap):
            return (-self.maxheap[0]+self.minheap[0])/2

        else:
            return -self.maxheap[0]
        