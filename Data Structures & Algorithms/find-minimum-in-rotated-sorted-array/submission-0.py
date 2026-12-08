class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        ans = nums[0]

        while l <= r:
            m = (l + r) // 2
            ans = min(ans, nums[m])
            if m + 1 < len(nums) and (nums[m] > nums[m + 1] or nums[m + 1] > nums[r]):
                l = m + 1
            else:
                r = m - 1

        return ans
