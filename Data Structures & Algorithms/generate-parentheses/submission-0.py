class Solution:

    def generateParenthesis(self, n: int) -> List[str]:
        brackets = []
        stack = []

        def internal(p: str, o: int, c: int):
            if c == n:
                brackets.append(p)
                return

            if o < n:
                internal(p + "(", o + 1, c)

            if o > c:
                internal(p + ")", o, c + 1)


        internal("", 0, 0)
        return brackets