class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        lo = max(weights)
        hi = sum(weights)
        
        while lo <= hi:
            mid = (lo + hi) // 2
            load = 0
            need = 1

            for w in weights:
                if load + w > mid:
                    need += 1
                    load = 0

                load += w

            if need > days:
                lo = mid + 1
            else:
                hi = mid - 1

        return lo
