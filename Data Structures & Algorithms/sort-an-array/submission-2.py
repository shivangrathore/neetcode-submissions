class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        lo, hi = min(nums), max(nums)
        cnt = [0] * (hi - lo + 1)

        for x in nums:
            cnt[x - lo] += 1

        out = []
        for i, c in enumerate(cnt):
            if c:
                out.extend([i + lo] * c)

        return out
