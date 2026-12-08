class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        m, n = len(board), len(board[0])
        def dfs(i, j, index):
            if len(word) == index:
                return True

            if i < 0 or j < 0 or i >= m or j >= n or word[index] != board[i][j]:
                return False

            temp = board[i][j]
            board[i][j] = "#"

            found = (
                dfs(i - 1, j, index + 1) or
                dfs(i + 1, j, index + 1) or
                dfs(i, j - 1, index + 1) or
                dfs(i, j + 1, index + 1)
            )

            board[i][j] = temp
            return found

        res = []

        for word in words:
            flag = False

            for i in range(m):
                if flag:
                    break

                for j in range(n):
                    if dfs(i, j, 0):
                        res.append(word)
                        flag = True
                        break

        return res