class Solution:
    def jump(self, nums: List[int]) -> int:
        memo = {len(nums) - 1: 0}
        def dfs(i):
            if i >= len(nums):
                return 0

            if i in memo:
                return memo[i]

            if nums[i] == 0:
                return float("inf")
 
            for j in range(i + 1, i + nums[i] + 1):
                jumps = 1 + dfs(j)
                if i in memo:
                    memo[i] = min(memo[i], jumps)
                else:
                    memo[i] = jumps

            return memo[i]


        dfs(0)
        return memo[0]
        