class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        e = defaultdict(list) 
        for u, v in edges:
            e[u].append(v)
            e[v].append(u)

        visiting = set()

        def visit(node, p):
            if node in visiting:
                return

            visiting.add(node)

            for nei in e[node]:
                if nei == p:
                    continue

                visit(nei, node)

        c = 0
        for i in range(n):
            if i not in visiting:
                visit(i, -1)
                c += 1

        return c
    