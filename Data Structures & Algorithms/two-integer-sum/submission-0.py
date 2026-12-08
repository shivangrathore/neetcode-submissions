class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        found = {} # n: i
        for i, n in enumerate(nums):
            d = target - n
            if d in found:
                return [found[d], i]
            else:
                found[n] = i

        