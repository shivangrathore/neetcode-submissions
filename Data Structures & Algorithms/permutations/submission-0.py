class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        sub = []
        used = [None] * len(nums)

        def dfs():
            if len(sub) == len(nums):
                res.append(sub.copy())
                return

            for i in range(len(nums)):
                if not used[i]:
                    used[i] = True
                    sub.append(nums[i])
                    dfs()
                    used[i] = False
                    sub.pop()

        dfs()
        return res

        dfs()
        return res