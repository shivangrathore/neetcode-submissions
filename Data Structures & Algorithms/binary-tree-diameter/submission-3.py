# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode], d: int = 0) -> int:
        def dfs(root):
            if not root:
                return (0, 0) # diameter, maxHeight

            dia1, h1 = dfs(root.left)
            dia2, h2 = dfs(root.right)
            dia3, h3 = h1 + h2, max(h1, h2) + 1

            return (max(dia1, dia2, dia3), h3)

        return dfs(root)[0]