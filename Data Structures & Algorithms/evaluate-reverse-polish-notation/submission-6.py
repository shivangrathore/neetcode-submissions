import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for t in tokens:
            if t == "*":
                b = st.pop()
                st[-1] *= b
            elif t == '/':
                b = st.pop()
                st[-1] = int(st[-1] / b)
            elif t == '-':
                b = st.pop()
                st[-1] -= b
            elif t == '+':
                b = st.pop()
                st[-1] += b
            else:
                st.append(int(t))

        return st[0]
