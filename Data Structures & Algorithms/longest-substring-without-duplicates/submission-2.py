class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0
        l = 0
        r = 0
        found = set()


        while r < len(s):
            while s[r] in found:
                found.remove(s[l])
                l += 1

            found.add(s[r])
            ans = max(ans, r - l + 1)
            r += 1

        return ans



