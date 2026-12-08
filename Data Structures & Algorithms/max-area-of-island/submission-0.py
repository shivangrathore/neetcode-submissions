class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        M = len(grid)
        N = len(grid[0])
        ans = 0

        def count(i, j):
            if i >= M or i < 0 or j >= N or j < 0:
                return 0

            if grid[i][j] == 0:
                return 0

            grid[i][j] = 0
            return 1 + count(i + 1, j) + count(i-1, j) + count(i, j + 1) + count(i, j - 1)

        for i in range(M):
            for j in range(N):
                ans = max(ans, count(i, j))

        return ans