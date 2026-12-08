class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache = [-1] * n
        def dfs(i):
            if i >= n:
                return 0

            if cache[i] != -1:
                return cache[i]

            one = cost[i] + dfs(i + 1)
            two = cost[i] + dfs(i + 2)

            cache[i] = min(one, two)
            return cache[i]

        return min(dfs(0), dfs(1))
