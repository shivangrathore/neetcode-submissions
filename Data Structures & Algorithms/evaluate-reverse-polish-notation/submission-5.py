import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        om = {
            '/': lambda a, b: int(a/b),
            '*': operator.mul,
            '+': operator.add,
            '-': operator.sub,
        }

        for t in tokens:
            if t in om:
                b = st.pop()
                a = st.pop()
                st.append(om[t](a, b))
            else:
                st.append(int(t))

        return st[0]
