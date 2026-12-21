class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        want = [0] * 26

        for c in s1:
            want[ord(c) - 97] += 1


        l = 0
        for r, c in enumerate(s2):
            i = ord(c) - 97
            want[i] -= 1

            while want[i] < 0:
                want[ord(s2[l]) - 97] += 1
                l += 1

            if r - l + 1 == len(s1):
                return True

        return False