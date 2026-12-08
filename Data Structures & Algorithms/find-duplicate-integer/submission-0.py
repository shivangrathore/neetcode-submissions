class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # 1-n inclusive (a only number is duplicated twice or thrice)
        return self.find(nums, 0)

    def find(self, nums: List[int], index: int) -> int:
        # We don't need base case
        value = nums[index]

        if value == 0:
            return index

        nums[index] = 0
        return self.find(nums, value)        

        