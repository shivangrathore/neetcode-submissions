class StockSpanner:
    def __init__(self):
        self.ans = []
        self.stack = []

    def next(self, price: int) -> int:
        value = 1
        while self.stack and self.stack[-1] <= price:
            value += self.ans[-1]
            self.ans.pop()
            self.stack.pop()
        
        self.stack.append(price)
        self.ans.append(value)
        return value

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)