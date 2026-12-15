class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1] * len(nums)
        right = 1
        n = len(nums)

        for i in range(1, n):
            left[i] *= left[i - 1] * nums[i - 1]

        for i in range(n - 1, -1, -1):
            left[i] = left[i] * right
            right *= nums[i]

        return left