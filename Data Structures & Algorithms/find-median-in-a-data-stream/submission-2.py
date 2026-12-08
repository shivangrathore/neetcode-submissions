class MedianFinder:
    def __init__(self):
        self.length = 0
        self.l = []
        self.r = []
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.l, -num)
        self.length += 1 

        if self.length == 1:
            return

        while len(self.l) != len(self.r) and self.length >= 2:
            while len(self.l) - len(self.r) > 1:
                heapq.heappush(self.r, -heapq.heappop(self.l))

            left_max = -self.l[0]
            right_min = self.r[0]

            
            if len(self.l) == len(self.r) and left_max <= right_min:
                break

            if (len(self.l) - len(self.r) == 1) and left_max <= right_min:
                break


            if left_max > right_min:
                if len(self.l) - len(self.r) > 0:
                    heapq.heappush(self.r, -heapq.heappop(self.l))
                    heapq.heappush(self.l, -heapq.heappop(self.r))
                else:
                    heapq.heappush(self.l, -heapq.heappop(self.r))



    def findMedian(self) -> float:
        if self.length % 2 == 0:
            return (-self.l[0] + self.r[0]) / 2
        else:
            return -self.l[0]
