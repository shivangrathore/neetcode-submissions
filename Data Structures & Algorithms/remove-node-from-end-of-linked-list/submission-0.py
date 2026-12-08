# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        fast = head
        length = 1

        while fast and fast.next:
            length += 2
            fast = fast.next.next
            
        if not fast:
            length -= 1

        current = head
        idx = 1

        if length - n == 0:
            return head.next

        while current:
            if idx == length - n:
                current.next = current.next.next
                break

            current = current.next
            idx += 1

        return head

        


        print(length)
