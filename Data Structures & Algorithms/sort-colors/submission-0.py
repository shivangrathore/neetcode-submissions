class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        lo, hi = 0, len(nums) - 1
        mi = 0

        while mi <= hi:
            if nums[mi] == 0:
                nums[lo], nums[mi] = nums[mi], nums[lo]
                if mi == lo:
                    mi += 1
                lo += 1
            elif nums[mi] == 1:
                mi += 1
            else:
                nums[hi], nums[mi] = nums[mi], nums[hi]
                hi -= 1