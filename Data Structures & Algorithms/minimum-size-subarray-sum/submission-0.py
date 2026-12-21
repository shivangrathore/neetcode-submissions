class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        s = 0
        res = float('inf')

        for r, x in enumerate(nums):
            s += x

            while s - nums[l] >= target:
                s -= nums[l]
                l += 1

            if s >= target and r - l + 1 < res:
                res = r - l + 1

        return 0 if res == float('inf') else res
