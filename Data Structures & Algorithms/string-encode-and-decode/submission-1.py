class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += s + "\0"

        return encoded

    def decode(self, s: str) -> List[str]:
        if "\0" not in s:
            return []

        words = []
        word = ""
        for c in s:
            if c == "\0":
                words.append(word)
                word = ""
            else:
                word += c

        return words
