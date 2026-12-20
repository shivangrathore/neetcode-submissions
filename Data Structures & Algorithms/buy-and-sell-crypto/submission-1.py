class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m = 0
        b = prices[0]
        for p in prices:
            if p > b:
                m = max(p-b, m)
            elif p < b:
                b = p
        return m