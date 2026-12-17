class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        bucket = [0] * (len(nums) + 1)
        for n in nums:
            if n > 0 and n <= len(nums):
                bucket[n - 1] = 1

        print(bucket)

        for i in range(len(bucket)):
            if bucket[i] == 0:
                return i + 1

        return -1