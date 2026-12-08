class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        want = Counter(s)

        for char in t:
            if want[char] < 1:
                return False

            want[char] -= 1

        return True


        