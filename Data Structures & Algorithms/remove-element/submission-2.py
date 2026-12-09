class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        c = len(nums) - 1
        i = 0
        while i <= c:
            if nums[i] == val:
                nums[i] = nums[c]
                c -= 1
            else:
                i += 1

        return c + 1