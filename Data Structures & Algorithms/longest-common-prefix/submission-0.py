class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        length = len(strs[0])
        for s in strs:
            while strs[0][:length] != s[:length]:
                length -= 1

        return strs[0][:length]