class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        c = len(nums) - 1

        for i, n in enumerate(nums):
            while nums[i] == val and c >= i:
                nums[i] = nums[c]
                c -= 1

        return c + 1
        