class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        // Early return if different lengths
        if (s.length !== t.length) return false;
        
        var sMap = new Map();
        var tMap = new Map();
        
        for (let i of s) {
            if (sMap.has(i)) {
                sMap.set(i, sMap.get(i) + 1);  // Fixed: use set/get
            } else {
                sMap.set(i, 1);
            }
        }

        for (let i of t) {
            if (tMap.has(i)) {
                tMap.set(i, tMap.get(i) + 1);  // Fixed: use set/get
            } else {
                tMap.set(i, 1);
            }
        }

        // Check all characters match
        for (const [key, value] of sMap) {
            if (value !== tMap.get(key)) {  // Added strict equality
                return false;
            }
        }
        return true;
    }
}
