class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        unique = list(count)
        target = len(unique) - k

        def quickSelect(l, r):
            pivot, p = count[unique[r]], l
            for i in range(l, r):
                if count[unique[i]] <= pivot:
                    unique[p], unique[i] = unique[i], unique[p]
                    p += 1

            unique[p], unique[r] = unique[r], unique[p]

            if p > target:
                return quickSelect(l, p - 1)
            elif p < target:
                return quickSelect(p + 1, r)
            else:
                return unique[p:]

        return quickSelect(0, len(unique) - 1)