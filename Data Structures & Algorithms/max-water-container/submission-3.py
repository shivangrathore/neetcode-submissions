class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            hl, hr = heights[l], heights[r]
            if hl < hr:
                area = hl * (r - l)
                if area > ans:
                    ans = area
                while l < r and heights[l] <= hl:
                    l += 1
            else:
                area = hr * (r - l)
                if area > ans:
                    ans = area
                
                while l < r and heights[r] <= hr:
                    r -= 1

        return ans
