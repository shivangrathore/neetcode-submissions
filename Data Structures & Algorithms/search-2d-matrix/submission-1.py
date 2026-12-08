class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1
        while left <= right:
            mp = left + (right - left) // 2
            row, col = mp // n, mp % n
            mid = matrix[row][col]
            if mid < target:
                left = mp + 1
            elif mid > target:
                right = mp - 1
            else:
                return True
        return False