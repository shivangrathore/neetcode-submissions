class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        s = 1
        sums = []

        for n in nums:
            sums.append(s)
            s *= n

        s = 1

        for i in range(len(nums) - 1, - 1, -1):
            sums[i] *= s
            s *= nums[i]

        return sums