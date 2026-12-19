class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        w = 1
        current = nums[0]

        for r in range(len(nums)):
            if current != nums[r]:
                nums[w] = nums[r]
                w += 1
                current = nums[r]

        return w
