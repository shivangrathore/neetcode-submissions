class Solution:
    def isValid(self, s: str) -> bool:
        paren = []
        m = {
            '(': ')',
            '{': '}',
            '[': ']'
        }

        for c in s:
            if c in m:
                paren.append(m[c])
            else:
                if not paren or paren[-1] != c:
                    return False

                paren.pop()

        return len(paren) == 0