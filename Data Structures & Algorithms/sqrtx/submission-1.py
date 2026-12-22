class Solution:
    def mySqrt(self, x: int) -> int:
        l = 1
        h = x

        while l <= h:
            mid = (l + h) // 2
            sq = mid ** 2
            if sq > x:
                h = mid - 1
            else:
                l = mid + 1

        return h