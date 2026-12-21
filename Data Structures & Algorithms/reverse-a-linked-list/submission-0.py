# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None
        curr = head

        while curr:
            # set next to revers
            next = curr.next
            # reverse pointer of prev
            curr.next = prev
            # set new prev to the curr as new head
            prev = curr
            # set new current to next initiated earlier to reverse full
            curr = next
    
        return prev
        