class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f'{len(s):03d}{s}' for s in strs)

    def decode(self, s: str) -> List[str]:
        res, i, n = [], 0, len(s)

        while i < n:
            length = int(s[i : i + 3])
            i += 3
            res.append(s[i:i + length])
            i += length

        return res