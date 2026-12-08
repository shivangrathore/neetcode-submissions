class Solution:
    def checkBox(self, board: List[List[str]], i: int, j: int):
        i *= 3
        j *= 3
        I = i + 3
        J = j + 3

        found = set()
        for col in range(i, I):
            for row in range(j, J):
                value = board[col][row]
                if value == ".":
                    continue
                if value in found:
                    return False
                found.add(value)

        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(3):
            for j in range(3):
                if not self.checkBox(board, i, j):
                    return False

        for i in range(9):
            # Check row
            row_chk = set()
            col_chk = set()
            for j in range(9):
                value = board[j][i]
                if value in row_chk:
                    return False
                    
                if value != ".":
                    row_chk.add(value)
                    

                value = board[i][j]
                if value in col_chk:
                    return False

                if value != ".":
                    col_chk.add(value)

            
        return True
        