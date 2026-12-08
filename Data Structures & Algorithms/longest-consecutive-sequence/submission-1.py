class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exists = set()
        visited = {}
        def visit(n: int) -> int:
            if n in visited:
                return visited[n]

            if n not in exists:
                return 0

            value = 1 + visit(n + 1)
            visited[n] = value
            return value

        for n in nums:
            exists.add(n)

        count = 0

        for n in nums:
            count = max(count, visit(n))

        return count
