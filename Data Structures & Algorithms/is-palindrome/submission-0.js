class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isPalindrome(s) {
        s = s.toUpperCase();
        s = s.replace(/[^a-zA-Z0-9]/g, '');
        console.log(s)

        let L = 0, R = s.length - 1

        while (L < R){
            if (s[L] != s[R]){
                return false
            }
            L += 1
            R -= 1
        }
        return true

    }
}
