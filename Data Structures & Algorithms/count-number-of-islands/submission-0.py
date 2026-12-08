class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        M = len(grid) 
        N = len(grid[0])
        num_islands = 0

        def fill(i, j):
            if i >= M or j >= N or i < 0 or j < 0:
                return

            if grid[i][j] == "0":
                return

            grid[i][j] = "0"

            fill(i - 1, j)
            fill(i + 1, j)
            fill(i, j + 1)
            fill(i, j - 1)


        for i in range(M):
            for j in range(N):
                if grid[i][j] == "1":
                    fill(i, j)
                    num_islands += 1

        return num_islands