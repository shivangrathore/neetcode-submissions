"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copyMap = {}
        original = head
        newHead = None
        while head:
            node = Node(head.val)
            if not newHead:
                newHead = node
            copyMap[head] = node
            head = head.next
        
        head = original
        while head:
            if head.next:
                copyMap[head].next = copyMap[head.next]

            if head.random:
                copyMap[head].random = copyMap[head.random]

            head = head.next

        return newHead



        