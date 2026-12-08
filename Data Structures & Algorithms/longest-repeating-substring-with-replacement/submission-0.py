class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)

        l = 0
        r = 0
        maxf = 0
        while r < len(s):
            count[s[r]] += 1
            maxf = max(count[s[r]], maxf)

            if (r - l + 1) - maxf > k:
                count[s[l]] -= 1
                l += 1

            r += 1

        return (r - l)


            


        