'''
Andrei's thinking space:

tasks is a list of uppercase chars

identical tasks, so identical chars, you have to wait n CPU cycles in between

Have to return minimum number of cpu cycles to complete all the tasks

The goal here would be to identify all the duplicates, and distance them at least n distance if possible

Structure:
You don't care about the chars themselves, as only what matters is the count for each, and cool off period between each.
To minimize CPU cycles, prioritise largest counts, and once used up, keep them away during cool off period until it's not possible to anymore

Convert list into counter, to then heapify into max heap
set time counter = 0
(to track largest counts)
pop largest count, place largest count -1 into queue, and set cool off period = t + n

keep doing it until both the heap and queue are empty
Put the queue items back into the heap after cool off period

if the heap is empty but there's still stuff in the queue, then that means the there's cool off bottleneck, just keep it running



Ideal test:
tasks = ["A"], n = 0


TC:


'''


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time_counter = 0 #we will return this

        count = Counter(tasks)
        max_heap = [-i for i in count.values()]
        heapq.heapify(max_heap)

        q = deque()

        while max_heap or q:
            time_counter += 1

            if max_heap:
                temp = 1 + heapq.heappop(max_heap) #add bcs it's positive
                if temp:
                    q.append([temp, time_counter+n])
            if q and q[0][1] == time_counter:
                heapq.heappush(max_heap, q.popleft()[0])
                

        return time_counter

