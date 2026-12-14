/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} head
     * @return {ListNode}
     */
    reverseList(head) {
        let Lpointer = null, Rpointer = head
        while (Rpointer != null){
            let temp = Rpointer.next
            Rpointer.next = Lpointer
            if (Lpointer == null){
                Lpointer = head
            }else {
                Lpointer = Rpointer
            }
            Rpointer = temp
        }
        return Lpointer
        
    }
}
