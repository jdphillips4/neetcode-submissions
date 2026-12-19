# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # K nodes in group, reverse it
        # treat k nodes as a list, reverseList and then need to store start of next values
        # why is this a hard what is missing? 
        # remains as is if not k nodes in group

        # dummy node for potentially modifying head of list
        # O(n)
        # track node before group, kth node, and node after group
        # getKth function, edge case not kth to break loop, reverse

        dummy = ListNode(0, head)
        groupPrev = dummy

        while True: 
            kth = self.getKth(groupPrev, k)
            if not kth:
                break
            groupNext = kth.next

            # reverse group
            prev = kth.next
            curr = groupPrev.next

            while curr != groupNext:
                oldnext = curr.next
                curr.next = prev
                prev = curr
                curr = oldnext
            # update groupPrev ptr
            temp = groupPrev.next  # old head, now tail
            groupPrev.next = kth   # connect previous group to new head
            groupPrev = temp       # advance to new tail

        return dummy.next
    
    def getKth(self, node, k):
        while node and k >0:
            node = node.next
            k -= 1
        return node


