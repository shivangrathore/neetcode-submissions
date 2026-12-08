def canMerge(a, b):
    if a[0] <= b[0] and a[1] >= b[0]:
        return True

    if a[1] >= b[0]:
        return True

    return False


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda e: e[0])

        if not len(intervals):
            return []

        cur = intervals[0]
        res = []

        for i in range(1, len(intervals)):
            interval = intervals[i]

            start_min = min(interval[0], cur[0])
            end_max = max(interval[1], cur[1])

            if not canMerge(cur, interval): 
                res.append(cur)
                cur = interval
            else:
                cur[0] = start_min
                cur[1] = end_max

        res.append(cur)
        return res