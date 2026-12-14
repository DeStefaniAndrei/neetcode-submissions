class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number}
     */
    search(nums, target) {
        let L = 0, R = nums.length - 1

        while (L <= R){
            
            let M = Math.floor((L + R) / 2);
        
            if (nums[M] === target) {
                return M
            }
            else if (target > nums[M]){
                L = M + 1
                M = Math.floor((L+R)/2)
                console.log(M)
            }else if (target < nums[M]){
                R = M - 1
                M = Math.floor((R+L)/2)
                console.log(M)
            }
        }
        return -1
    }
}
