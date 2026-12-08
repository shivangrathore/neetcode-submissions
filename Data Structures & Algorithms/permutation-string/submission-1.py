from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        counter = Counter(s1)
        matched = len(s1)

        l = 0

        for r in range(len(s2)):
            if counter[s2[r]] > 0:
                matched -= 1
            counter[s2[r]] -= 1

            if r - l + 1 > len(s1):
                if counter[s2[l]] >= 0:
                    matched += 1
                counter[s2[l]] += 1
                l += 1

            if matched == 0:
                return True

        return False

        

