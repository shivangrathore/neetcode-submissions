class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        days = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack:
                idx, temp = stack[-1]

                if temp < t:
                    days[idx] = i - idx 
                    stack.pop()
                else:
                    break
                
            stack.append([i, t])

        return days



        