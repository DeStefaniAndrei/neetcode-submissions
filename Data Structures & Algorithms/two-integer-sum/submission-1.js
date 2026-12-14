class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        var hashMap = new Map();
        
        for (let i = 0; i < nums.length; i++) {
            const num = nums[i];
            const complement = target - num;
            
            if (hashMap.has(complement)) {
                return [hashMap.get(complement), i];
            }
            
            hashMap.set(num, i);
        }
    }
}
