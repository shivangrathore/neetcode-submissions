class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre = {i: [] for i in range(numCourses)} 
        for c, p in prerequisites:
            pre[c].append(p)

        visiting = set()

        def dfs(c):
            if c in visiting:
                return False

            if not pre[c]:
                return True

            visiting.add(c)
            for p in pre[c]:
                if not dfs(p):
                    return False

            visiting.remove(c)
            pre[c] = []
            return True
            
        for c in range(numCourses):
            if not dfs(c):
                return False

        return True