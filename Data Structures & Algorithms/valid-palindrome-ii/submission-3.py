class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        skip = 0
        while l < r:
            if s[l] != s[r]:
                skip += 1
                l += 1
            else:
                l += 1
                r -= 1

        if skip <= 1:
            return True

        l = 0
        r = len(s) - 1
        skip = 0
        while l < r:
            if s[l] != s[r]:
                skip += 1
                r -= 1
            else:
                l += 1
                r -= 1

        if skip <= 1:
            return True

        return False