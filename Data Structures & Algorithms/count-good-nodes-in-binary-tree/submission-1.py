# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        q = deque([(root, root.val - 1)])
        res = 0
        while q:
            node, m = q.popleft()

            if node.val >= m:
                res += 1
                m = node.val

            if node.left:
                q.append((node.left, m))

            if node.right:
                q.append((node.right, m))

        return res

            