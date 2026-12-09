# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        sp = head
        fp = head

        while fp is not None:
            if fp.next is None:
                return sp
            sp = sp.next
            fp = fp.next.next
        return sp
        