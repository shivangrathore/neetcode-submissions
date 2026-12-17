class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c1, c2, n1, n2 = 0, 0, None, None

        for x in nums:
            if x == n1:
                c1 += 1
            elif x == n2:
                c2 += 1
            elif c1 == 0:
                n1 = x
                c1 = 1
            elif c2 == 0:
                n2 = x
                c2 = 1
            else:
                c1 -= 1
                c2 -= 1

        res = []
        for n in [n1, n2]:
            if nums.count(n) > len(nums) // 3:
                res.append(n)

        return res