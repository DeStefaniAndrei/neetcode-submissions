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
     * @param {ListNode} list1
     * @param {ListNode} list2
     * @return {ListNode}
     */
    mergeTwoLists(list1, list2) {
        let dummy = new ListNode()
        let list3 = dummy

        while (list1 && list2){
            if(list1.val <= list2.val){
                list3.next = list1
                list1 = list1.next
            }else if (list2.val < list1.val){
                list3.next = list2
                list2 = list2.next
            }
            list3 = list3.next
        }
        if (list1){
            list3.next = list1
        }else if (list2){
            list3.next = list2
        }
        return dummy.next
        //this works since you're adding a whole list every time, but then you're cutting it off and creating a new list after checking every new node. Also can use a dummy node and go to the one in front of it in order to not have to initialize

    }
}
