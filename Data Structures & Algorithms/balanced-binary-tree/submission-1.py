# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            if not root:
                return [0, True] # height, balanced

            left = dfs(root.left)
            right = dfs(root.right)
            height = max(left[0], right[0]) + 1

            if not left[1] or not right[1]:
                return [height, False]

            if abs(left[0] - right[0]) <= 1:
                return [height, True]

            return [height, False]

        return dfs(root)[1]


        