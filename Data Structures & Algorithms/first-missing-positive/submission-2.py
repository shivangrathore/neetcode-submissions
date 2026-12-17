class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        size = len(nums)
        for i in range(size):
            n = nums[i]
            while 1 <= n <= len(nums) and nums[n - 1] != n:
                nums[n-1], n = n, nums[n-1]

        for i in range(size):
            if nums[i] != i + 1:
                return i + 1

        return len(nums) + 1
