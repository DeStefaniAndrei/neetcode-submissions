class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit(prices) {
        let maxP = 0, L = 0, R = 0
        while (R < prices.length-1){
            R += 1
            while (prices[R] - prices[L] < 0){
                L += 1
            }
            
            maxP = Math.max(maxP, prices[R] - prices[L])

        }
        return maxP
    }
}
