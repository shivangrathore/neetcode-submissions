class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(l, r):
            if r == l:
                return [nums[r]]

            m = (l + r) // 2
            a = merge(l, m)
            b = merge(m + 1, r)

            if a[-1] < b[0]:
                return a + b

            ans = []
            push = ans.append

            i = j = 0
            na, nb = len(a), len(b)

            while i < na and j  < nb:
                if a[i] < b[j]:
                    push(a[i])
                    i += 1
                else:
                    push(b[j])
                    j += 1

            ans += a[i:] if i < na else b[j:]
            return ans


        return merge(0, len(nums) - 1)