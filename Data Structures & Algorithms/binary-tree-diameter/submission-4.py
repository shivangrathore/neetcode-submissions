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

            left = dfs(root.left)
            right = dfs(root.right)

            myHeight = max(left[1], right[1]) + 1

            return max(left[0], right[0], left[1] + right[1]), myHeight

        return dfs(root)[0]
