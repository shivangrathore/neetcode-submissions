# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack1 = []
        if p:
            stack1.append([p, True])
            
        stack2 = []

        if q:
            stack2.append([q, True])

        while stack1 and stack2:
            p, pleft = stack1.pop()
            q, qleft = stack2.pop()
            if p.val != q.val or pleft != qleft:
                return False

            if p.left:
                stack1.append([p.left, True])
            if p.right:
                stack1.append([p.right, False])
            if q.left:
                stack2.append([q.left, True])
            if q.right:
                stack2.append([q.right, False])

        if stack1 or stack2:
            return False

        return True
        