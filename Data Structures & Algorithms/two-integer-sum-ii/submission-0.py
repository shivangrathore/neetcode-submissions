class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1


        while l < r:
            while l < r and (numbers[r] + numbers[l]) > target:
                r -= 1

            while l < r and (numbers[r] + numbers[l]) < target:
                l += 1

            if numbers[l] + numbers[r] == target:
                break

        return [l + 1, r + 1]

        