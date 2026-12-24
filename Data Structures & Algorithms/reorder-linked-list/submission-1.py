# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s= head
        f= head.next
        while f and f.next:
            s = s.next
            f = f.next.next
        se = s.next
        pre = s.next = None
        while se:
            nex = se.next
            se.next = pre
            pre = se
            se = nex
        first, second = head, pre
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2