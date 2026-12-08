class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def get_weight(s: str):
            return tuple(sorted(s))

        d = defaultdict(list) 

        for s in strs:
            d[get_weight(s)].append(s)

 
        return list(d.values())