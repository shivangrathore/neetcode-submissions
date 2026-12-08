from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProd = nums[0]
        currMin = nums[0]
        currMax = nums[0]

        for i in range(1, len(nums)):
            if nums[i] < 0:
                currMin, currMax = currMax, currMin 

            currMax = max(nums[i], nums[i] * currMax)
            currMin = min(nums[i], nums[i] * currMin)
            
            maxProd = max(maxProd, currMax)

        return maxProd

