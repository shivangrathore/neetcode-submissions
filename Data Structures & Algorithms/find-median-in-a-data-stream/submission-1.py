class MedianFinder:
    def __init__(self):
        self.nums = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.nums, num)
        print(self.nums)


    def findMedian(self) -> float:
        N = len(self.nums)
        clone = self.nums.copy()
        if N % 2 == 0:
            x = clone[0]
            y = clone[0]
            for i in range(N // 2 + 1):
                x = y
                y = heapq.heappop(clone)
            return (x + y) / 2 
        else:
            x = clone[0]
            for i in range(N // 2 + 1):
                x = heapq.heappop(clone)

            return x