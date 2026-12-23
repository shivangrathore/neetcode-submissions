class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l = max(nums)
        r = sum(nums)


        while l <= r:
            mid = (l + r) // 2
            curr = 1
            load = 0

            for n in nums:
                load += n
                if load > mid:
                    curr += 1
                    load = n

                    if curr > k:
                        break

            if curr > k:
                l = mid + 1
            else:
                r = mid - 1

        return l