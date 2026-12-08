"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        nodes = {} 

        def dfs(n):
            if n in nodes:
                return nodes[n]

            clone = Node(n.val)
            nodes[n] = clone

            for nei in n.neighbors:
                new = dfs(nei)
                clone.neighbors.append(new)

            return clone

        return dfs(node)