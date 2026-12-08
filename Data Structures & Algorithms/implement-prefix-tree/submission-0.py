class Node:
    def __init__(self):
        self.children = [None] * 26
        self.eow = False

class PrefixTree:
    def __init__(self):
        self.root = Node()
        
    def insert(self, word: str) -> None:
        root = self.root
        for l in word:
            idx = ord(l) - ord('a')
            if not root.children[idx]:
                root.children[idx] = Node()

            root = root.children[idx]

        root.eow = True



    def search(self, word: str) -> bool:
        root = self.root
        for l in word:
            idx = ord(l) - ord('a')
            if root.children[idx] is None:
                return False

            root = root.children[idx]

        return root.eow
        

    def startsWith(self, prefix: str) -> bool:
        root = self.root
        for l in prefix:
            idx = ord(l) - ord('a')
            if root.children[idx] is None:
                return False

            root = root.children[idx]

        return True
        
        