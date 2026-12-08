class Disjoint:
    def __init__(self, n):
        self.p = [i for i in range(n+1)]
    
    def find(self, i):
        if self.p[i] == i:
            return i

        return self.find(self.p[i])

    def union(self, a, b):
        x = self.find(a)
        y = self.find(b)

        if x == y:
            return

        self.p[y] = x

    def areFriends(self, a, b):
        return self.find(a) == self.find(b)



class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        d = Disjoint(len(edges))
        for u, v in edges:
            if d.areFriends(u, v):
                return [u, v]

            d.union(u, v)

        return
        