# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, m = -200):
            if not root:
                return 0

            res = 0

            if root.val >= m:
                res += 1
                m = root.val

            return res + dfs(root.left, m) + dfs(root.right, m)

        return dfs(root)

            