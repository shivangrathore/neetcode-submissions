class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c1 = c2 = 0
        n1 = n2 = None

        for x in nums:
            if x == n1:
                c1 += 1
            elif x == n2:
                c2 += 1
            elif c1 == 0:
                n1, c1 = x, 1
            elif c2 == 0:
                n2, c2 = x, 1
            else:
                c1 -= 1
                c2 -= 1

        c1 = c2 = 0

        for x in nums:
            if x == n1:
                c1 += 1
            elif x == n2:
                c2 += 1

        res = []
        threshold = len(nums) // 3

        if c1 > threshold:
            res.append(n1)
        if c2 > threshold:
            res.append(n2)

        return res