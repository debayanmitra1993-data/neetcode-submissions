# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None:
            return False
        
        fp = head
        sp = head

        while fp is not None:
            sp = sp.next
            if fp.next is None:
                return False
            fp = fp.next.next

            if sp == fp:
                return True

        return False
