# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def valid(root, m, M):
            if not root:
                return True

            if not (root.val > m and root.val < M):
                return False

            return valid(root.left, m, root.val) and valid(root.right, root.val, M)

        return valid(root, float("-inf"), float('inf'))
        