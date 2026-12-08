class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["." for i in range(n)] for i in range(n)]
        cols = set()
        pos_diag = set()
        neg_diag = set()
        res = []


        def dfs(row):
            if row == n:
                res.append(["".join(row) for row in board])
                return

            for col in range(n):
                if col in cols or row + col in pos_diag or row - col in neg_diag:
                    continue

                cols.add(col)
                pos_diag.add(row + col)
                neg_diag.add(row - col)
                board[row][col] = "Q"
                dfs(row + 1)
                board[row][col] = "."
                cols.remove(col)
                pos_diag.remove(row + col)
                neg_diag.remove(row - col)

        dfs(0)
        return res
        