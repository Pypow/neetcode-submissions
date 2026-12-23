# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # reverse the 2nd half
        prev = None
        cur = slow
        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        first = head
        second = prev
        # intertwine the two lists
        while first and second: 
            tfirst = first.next
            tsecond = second.next
            first.next = second
            second.next = tfirst
            first = tfirst
            second = tsecond
        
