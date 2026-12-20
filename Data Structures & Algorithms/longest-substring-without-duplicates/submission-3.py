class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        start = 0
        longest = 0

        for end, char in enumerate(s):
            while char in window:
                window.remove(s[start])
                start += 1

            window.add(char)
            longest = max(end - start + 1, longest)

        return longest