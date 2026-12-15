class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s

        return res

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        print(s)

        while i < len(s):
            count = 0
            while s[i] != "#":
                count *= 10
                count += int(s[i])
                i += 1

            i += 1
            ans.append(s[i:i + count])
            i += count

        return ans
            

