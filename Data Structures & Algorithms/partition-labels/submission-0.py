class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastElements = {} 

        for i, c in enumerate(s):
            lastElements[c] = i

        start = end = 0
        res = []

        for i, c in enumerate(s):
            end = max(end, lastElements[c])

            if i == end:
                res.append(end - start + 1)
                start = i + 1

        return res


    