class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(l, r):
            if r - l == 0:
                return [nums[r]]

            m = (l + r) // 2
            a = merge(l, m)
            b = merge(m + 1, r)

            ans = []
            aI = 0
            bI = 0

            while aI < len(a) and bI  < len(b):
                if a[aI] < b[bI]:
                    ans.append(a[aI])
                    aI += 1
                else:
                    ans.append(b[bI])
                    bI += 1

            while aI < len(a):
                ans.append(a[aI])
                aI += 1

            while bI < len(b):
                ans.append(b[bI])
                bI += 1

            return ans


        return merge(0, len(nums) - 1)