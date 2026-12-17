class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand = {}

        for n in nums:
            if len(cand) < 2 and n not in cand:
                cand[n] = 1
                continue

            if not cand.get(n):
                for c in cand:
                    cand[c] -= 1
            else:
                cand[n] += 1

            for c in cand.copy():
                if cand[c] <= 0:
                    del cand[c]

        res = []
        for c in cand:
            if nums.count(c) > len(nums) // 3:
                res.append(c)

        return res