class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        want = Counter(s1)
        total = 0
        l = 0

        for r, char in enumerate(s2):
            want[char] -= 1

            while want[char] < 0:
                want[s2[l]] += 1
                l += 1

            if r - l + 1 == len(s1):
                return True

        return False