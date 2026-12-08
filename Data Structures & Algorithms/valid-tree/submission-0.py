class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        e = defaultdict(list)
        for u, v in edges:
            e[u].append(v)
            e[v].append(u)

        visit = set()

        def dfs(node, p):
            if node in visit:
                return False

            visit.add(node)

            for nei in e[node]:
                if nei == p:
                    continue

                if not dfs(nei, node):
                    return False

            return True

        return dfs(0, -1) and len(visit) == n
