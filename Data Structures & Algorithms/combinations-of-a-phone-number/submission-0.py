class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        res = []

        def dfs(i, j, ltrs):
            if i >= len(digits):
                if ltrs:
                    res.append(ltrs)
                return

            digit = digits[i]
            ltrs += letters[digit][j]
            dfs(i + 1, 0, ltrs)
            if j + 1 < len(letters[digit]):
                ltrs = ltrs[:-1]
                dfs(i, j + 1, ltrs)

        dfs(0, 0, "")
        return res