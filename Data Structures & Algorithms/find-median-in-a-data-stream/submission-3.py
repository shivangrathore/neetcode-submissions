class MedianFinder:
    def __init__(self):
        self.l = []
        self.r = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.l, -num)

        if self.l and self.r and -self.l[0] > self.r[0]:
            heapq.heappush(self.r, -heapq.heappop(self.l))

        if len(self.l) > len(self.r) + 1:
            heapq.heappush(self.r, -heapq.heappop(self.l))
        elif len(self.r) > len(self.l):
            heapq.heappush(self.l, -heapq.heappop(self.r))



    def findMedian(self) -> float:
        if len(self.l) > len(self.r):
            return -self.l[0]

        return (-self.l[0] + self.r[0]) / 2
