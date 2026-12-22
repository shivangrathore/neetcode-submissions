class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo = 1
        hi = max(piles)

        while lo <= hi:
            m = (lo + hi) // 2
            hours = 0
            for p in piles:
                hours += math.ceil(p / m)

            if hours > h:
                lo = m + 1
            else:
                hi = m - 1

        return lo