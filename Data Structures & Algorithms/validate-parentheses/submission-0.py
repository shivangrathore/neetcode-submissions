class Solution:
    def isValid(self, s: str) -> bool:
        st = []

        brackets = {']': '[', '}': '{', ')': '('}
        for b in s:
            if b in brackets:
                if len(st) and st[-1] == brackets[b]:
                    st.pop(-1)
                else:
                    return False
            else:
                st.append(b)


        return len(st) == 0
                


        