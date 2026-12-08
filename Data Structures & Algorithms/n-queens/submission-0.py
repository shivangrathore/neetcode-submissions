class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["." for i in range(n)] for i in range(n)]
        queens = [] # (x, y)
        def isAvail(R, C):
            for (r, c) in queens:
                if R == r or C == c:
                    return False

                if abs(C - c) == abs(R - r):
                    return False

            return True

        res = []

        def dfs(i):
            if i >= n:
                res.append(["".join(row) for row in board])
                return

            for j in range(n):
                if isAvail(i, j):
                    board[i][j] = "Q"
                    queens.append((i, j))
                    dfs(i + 1)
                    board[i][j] = "."
                    queens.pop()

        dfs(0)
        return res
        