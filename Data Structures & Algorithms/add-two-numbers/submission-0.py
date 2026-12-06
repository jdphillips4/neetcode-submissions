# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # output is same format
        # starts with 1s digit, keeps going
        # add them and account for overflow
        # edge cases: diff sizes treat as 0, carry overflwo
        dummy = ListNode()
        curr = dummy
        carry = 0
        while l1 or l2 or carry: # need carry here for edge case
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            
            # new digit
            val = v1 + v2 + carry
            carry = val // 10 
            val = val % 10 # remainder
            curr.next = ListNode(val)

            # update ptrs
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        return dummy.next
