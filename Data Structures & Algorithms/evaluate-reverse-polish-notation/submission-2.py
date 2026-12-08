import operator as op

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = {'+': op.add, '-': op.sub, '*': op.mul, '/': op.truediv}
        for t in tokens:
            if t in operations:
                b = stack.pop()
                a = stack.pop()
                ans = int(operations[t](a, b))
                stack.append(ans)
            else:
                stack.append(int(t))

        return stack[0]
