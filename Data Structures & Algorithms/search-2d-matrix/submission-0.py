class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def searchRow(row: int):
            l = 0
            r = len(matrix[0]) - 1

            while l <= r:
                m = (r + l) // 2
                if matrix[row][m] < target:
                    l = m + 1
                elif matrix[row][m] > target:
                    r = m - 1
                else:
                    return True

            return False

        l = 0
        r = len(matrix) - 1

        while l <= r:
            m = (l + r) // 2
            found = searchRow(m)
            if found:
                return True

            if matrix[m][-1] < target:
                l = m + 1
            else:
                r = m - 1

        return False


     