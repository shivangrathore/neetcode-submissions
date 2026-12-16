class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b = prices[0]
        profit = 0

        for p in prices:
            if p > b:
                profit += p - b
                b = p

            if b > p:
                b = p

        return profit