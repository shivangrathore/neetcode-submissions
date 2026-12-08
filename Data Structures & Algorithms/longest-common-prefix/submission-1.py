
from typing import List


class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False

    def insert(self, word: str) -> None:
        curr = self

        for char in word:
            idx = ord(char) - ord('a')

            if curr.children[idx] is None:
                curr.children[idx] = Trie()

            curr = curr.children[idx]

        curr.is_end = True


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        root = Trie()

        # Step 1: Insert all strings
        for word in strs:
            root.insert(word)

        # Step 2: Traverse the Trie
        curr = root
        prefix = []

        while True:
            # Stop if current node marks the end of a word
            if curr.is_end:
                break

            # Find existing children
            children = [
                (i, child)
                for i, child in enumerate(curr.children)
                if child is not None
            ]

            # Stop if there are zero or multiple children
            if len(children) != 1:
                break

            idx, child = children[0]

            # Add the character to our prefix
            prefix.append(chr(idx + ord('a')))

            curr = child

        return "".join(prefix)
