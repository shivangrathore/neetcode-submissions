class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exists = set()
        for n in nums:
            exists.add(n)

        count = 0
        for n in nums:
            cc = 0
            while n in exists:
                cc += 1
                count = max(cc, count)
                n += 1

        return count
