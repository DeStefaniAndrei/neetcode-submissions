class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        var myMap = new Map()

        for (let i in nums){
            if (myMap.has(nums[i])){
                return true
            }
            else{
                myMap.set(nums[i], 1)
            }
        }
        return false
        
    }
}
