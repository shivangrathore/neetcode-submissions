class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = ans = 0
        while l < len(arr) - k:
            if x - arr[l] > arr[l + k] - x:
                l += 1
                ans = l
            else:
                l += 1

        return arr[ans:ans+k]