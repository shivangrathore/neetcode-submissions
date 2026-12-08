class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque()
        self.fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    self.fresh += 1

        def addFruit(r, c):
            if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] != 1:
                return 0

            grid[r][c] = 2
            q.append((r, c))
            self.fresh -= 1
            return 1

        
        mint = 0
        while q and self.fresh > 0:
            mint += 1
            for _ in range(len(q)):
                r, c = q.popleft()
                addFruit(r - 1, c)
                addFruit(r + 1, c)
                addFruit(r, c - 1)
                addFruit(r, c + 1)


        if self.fresh != 0:
            return -1

        return mint
