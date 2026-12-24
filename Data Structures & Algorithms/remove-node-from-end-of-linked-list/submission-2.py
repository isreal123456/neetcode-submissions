# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head, n):

        # Reverse the list
        prev = None
        cur = head

        while cur:
            nex = cur.next
            cur.next = prev
            prev = cur
            cur = nex

        head = prev

        # Remove the Nth node
        if n == 1:
            head = head.next
        else:
            cur = head
            for i in range(n - 2):
                cur = cur.next

            cur.next = cur.next.next

        # Reverse again
        prev = None
        cur = head

        while cur:
            nex = cur.next
            cur.next = prev
            prev = cur
            cur = nex

        return prev