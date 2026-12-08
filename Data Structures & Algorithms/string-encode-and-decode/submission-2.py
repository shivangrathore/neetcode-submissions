class Solution:

    def encode(self, strs: List[str]) -> str:
        # Neetcode solution
        encoded = ""

        for s in strs:
            encoded += str(len(s)) + "$" + s

        return encoded

    def decode(self, s: str) -> List[str]:
        words = []

        cnt = 0
        i = 0
        while i < len(s):
            if s[i].isdigit():
                cnt *= 10
                cnt += int(s[i])

            if s[i] == "$":
                words.append(s[i + 1: i + 1 + cnt])
                i += cnt
                cnt = 0 

            i += 1

        return words






