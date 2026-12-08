# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        visible = []
        q = deque([root])

        while q:
            right = None
            for i in range(len(q)):
                node = q.popleft()
                if not node:
                    continue

                right = node

                q.append(node.left)
                q.append(node.right)

            if right:
                visible.append(right.val)

        return visible
                



        
        