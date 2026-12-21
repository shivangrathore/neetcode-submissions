class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        for r, x in enumerate(nums):
            while q and nums[q[-1]] <= x:
                q.pop()

            q.append(r)

            if r - q[0] >= k:
                q.popleft()

            if r >= k - 1:
                res.append(nums[q[0]])

        return res
