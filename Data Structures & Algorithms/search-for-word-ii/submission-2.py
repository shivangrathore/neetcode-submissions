class TreeNode:
    def __init__(self):
        self.children = [None] * 26
        self.eow = False
        self.idx = -1

    def insertWord(self, word, idx):
        node = self

        for l in word:
            char_idx = ord(l) - ord('a')
            if not node.children[char_idx]:
                node.children[char_idx] = TreeNode()

            node = node.children[char_idx]

        node.eow = True
        node.idx = idx

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TreeNode()
        for idx, word in enumerate(words):
            root.insertWord(word, idx)

        res = []
        m, n = len(board), len(board[0])

        def dfs(i, j, node):
            if node.eow:
                node.eow = False
                res.append(words[node.idx])

            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] == "*":
                return

            c = board[i][j]
            idx = ord(c) - ord('a')
            node = node.children[idx]

            if not node:
                return

            temp = board[i][j]
            board[i][j] = '*'
            dfs(i + 1, j, node)
            dfs(i - 1, j, node)
            dfs(i, j + 1, node)
            dfs(i, j - 1, node)
            board[i][j] = temp

        for i in range(m):
            for j in range(n):
                dfs(i, j, root)

        return res

