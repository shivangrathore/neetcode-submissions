class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)
        dp[len(nums)] = 1


        def dfs(i):
            if dp[i] > 0:
                return dp[i]

            m = 0

            for j in range(i, len(nums)):
                if nums[i] < nums[j]:
                    m = max(m, dfs(j))

            dp[i] = m + 1
            return dp[i]


        m = 0

        for i in range(len(nums)):
            m = max(m, dfs(i))

        return m