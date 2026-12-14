class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s) {
        var stack = []
        var hashMap = new Map(
            [
                [")","("],
                ["}","{"],
                ["]","["]
            ]
        )

        for (let c of s){
            if(hashMap.has(c)){
                if(stack && stack[stack.length-1] == hashMap.get(c)){
                    stack.pop()
                }else{
                    return false
                }
            }else{
                stack.push(c)
            }
        }

        return stack.length == 0 ? true : false
        

    }
}
