class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        l = 0
        windowL, size = 0, float('inf')

        for r, char in enumerate(s):
            if need[char] > 0:
                missing -= 1

            need[char] -= 1

            if missing == 0:
                while need[s[l]] < 0:
                    need[s[l]] += 1
                    l += 1

                if r - l + 1 < size:
                    size = r - l + 1
                    windowL = l

        if size == float('inf'):
            return ""
        return s[windowL:windowL+size]
