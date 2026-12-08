# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse after slow pointer
        second = slow.next
        prev =   slow.next = None

        while second:
            node = second.next
            second.next = prev
            prev = second
            second = node

        first, second = head, prev

        while second:
            t_first = first.next
            t_second = second.next
            first.next = second
            second.next = t_first

            first = t_first
            second = t_second