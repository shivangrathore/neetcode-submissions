class Solution:
    def isPalindrome(self, s: str) -> bool:
        def is_alpha(c: str):
            return 122 >= ord(c) >= 97 or (57 >= ord(c) >= 48)
        l = 0
        r = len(s) - 1

        while l < r:
            while l < r and not is_alpha(s[l].lower()):
                l += 1

            while r > l and not is_alpha(s[r].lower()):
                r -= 1

            if s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1

        return True



                
        
        