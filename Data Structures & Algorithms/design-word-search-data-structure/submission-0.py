class Node:
    def __init__(self):
        self.children = [None] * 26
        self.eow = False

class WordDictionary:
    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        node = self.root
        for l in word:
            idx = ord(l) - ord('a')
            if node.children[idx] is None:
                node.children[idx] = Node()

            node = node.children[idx]

        node.eow = True

    def search(self, word: str) -> bool:
        def dfs(j, root):
            if not root:
                return False

            cur = root

            for i in range(j, len(word)):
                c = word[i]
                if c == ".":
                    for child in cur.children:
                        if child and dfs(i + 1, child):
                            return True

                    return False

                elif not cur.children[ord(c) - ord('a')]:
                    return False

                else:
                    cur = cur.children[ord(c) - ord('a')]

            return cur.eow

        return dfs(0, self.root)