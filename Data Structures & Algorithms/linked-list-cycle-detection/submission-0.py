# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        wasFound = set()

        while head:
            wasFound.add(head)
            if head.next in wasFound:
                return True

            head = head.next

        return False
        