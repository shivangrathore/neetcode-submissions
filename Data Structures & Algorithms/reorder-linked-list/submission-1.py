# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while slow.next and fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse after slow pointer
        prev = None
        current = slow.next
        slow.next = None

        while current:
            node = current.next
            current.next = prev
            prev = current
            current = node

        current = head
        first = head
        second = prev

        while first and second:
            if current == first:
                first.next, first = second, first.next
            else:
                second.next, second = first, second.next

            current = current.next