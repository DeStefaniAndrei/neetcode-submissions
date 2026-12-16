'''

Sliding window:

profit = 0
buy pointer and sell pointer

start by buying at index 0, and selling at 1
if [s] - [b] is negative, or equal:
    set buying price at index [s]
    

if [s] - [b] is positive:
    update profit if this value is bigger

s += 1

time complexity O(2n) = O(n)
memory complexity O(1)

'''

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b, s = 0, 1
        profit = 0

        while s < len(prices):
            if prices[s] - prices[b] <= 0:
                b = s

            if prices[s] - prices[b] > 0:
                profit = prices[s] - prices[b] if prices[s] - prices[b] > profit else profit

            s += 1

        return profit
