class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        can = None
        count = 0

        for n in nums:
            if not count:
                can = n

            count += 1 if can == n else -1

        return can