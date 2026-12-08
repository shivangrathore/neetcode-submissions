class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = defaultdict(lambda: 0)

        for n in nums:
            ans[n] += 1


        return list(sorted(ans, key=lambda e: ans[e], reverse=True))[:k]
        
            
        