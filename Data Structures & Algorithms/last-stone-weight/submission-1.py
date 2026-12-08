class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-w for w in stones]
        heapq.heapify(stones)

        while len(stones) > 1: # The length is 2
            a = heapq.heappop(stones)
            b = heapq.heappop(stones)

            if a < b: # We will use less than because we are converting those values to negative
                heapq.heappush(stones, a - b)
            elif a > b:
                heapq.heappush(stones, b - a)

        if len(stones) == 0:
            return 0

        return -stones[0]




        