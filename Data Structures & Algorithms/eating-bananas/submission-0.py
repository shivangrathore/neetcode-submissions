class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)


        for i in range(low, high + 1):
            hours = 0
            
            for p in piles:
                hours += math.ceil(p / i)
            
            if hours <= h:
                return i

        

