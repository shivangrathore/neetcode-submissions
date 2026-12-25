class Solution:
    def findInMountainArray(self, target: int, arr: 'MountainArray') -> int:
        n = arr.length()
        lo = 1
        hi = n - 2


        peek = 0
        mid = 0

        while lo <= hi:
            mid = (lo + hi) // 2
            peek = arr.get(mid)
            peekl =  arr.get(mid-1)
            peekr = arr.get(mid+1)

            if peekl > peek:
                hi = mid - 1
            elif peekr > peek:
                lo = mid + 1
            else:
                break

        l = 0
        h = mid

        while l <= h:
            m = (l + h) // 2
            t = arr.get(m)
            if t < target:
                l = m + 1
            elif t > target:
                h = m - 1
            else:
                return m

        l = mid + 1
        h = n - 1

        while l <= h:
            m = (l + h) // 2
            t = arr.get(m)
            if t < target:
                h = m - 1
            elif t > target:
                l = m + 1
            else:
                return m
        
        return -1