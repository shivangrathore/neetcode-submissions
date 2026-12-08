class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False

        target = sum(nums) // 2
        dp = set()
        dp.add(0)


        for i in range(len(nums) - 1, -1, -1):
            for t in list(dp):
                if t + nums[i] == target:
                    return True
                dp.add(t + nums[i])

        return True if target in dp else False