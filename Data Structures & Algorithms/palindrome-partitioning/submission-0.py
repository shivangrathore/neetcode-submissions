class Solution:
    def partition(self, s: str) -> List[List[str]]:
        sub = []
        res = []
        
        def isPali(i, j):
            while i < j:
                if s[i] != s[j]:
                    return False

                i, j = i + 1, j - 1

            return True

        def bt(i):
            if i >= len(s):
                res.append(sub.copy())
                return

            for j in range(i, len(s)):
                if isPali(i, j):
                    sub.append(s[i: j + 1])
                    bt(j + 1)
                    sub.pop()

        bt(0)
        return res