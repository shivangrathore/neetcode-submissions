class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sum = 0
        prefix = {0: 1}
        total = 0

        for n in nums:
            sum += n
            diff = sum - k
            if diff in prefix:
                total += prefix[diff]

            prefix[sum] = prefix.get(sum, 0) + 1

        return total