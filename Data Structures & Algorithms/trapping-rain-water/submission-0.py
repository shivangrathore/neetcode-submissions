class Solution:
    def trap(self, height: List[int]) -> int:
        amount = 0
        stack = []
        last_max = 0

        for i, h in enumerate(height):
            if last_max <= h:
                while stack:
                    idx, ht = stack.pop()
                    amount += min(last_max, h) - ht                                       

            stack.append((i, h))
            last_max = max(last_max, h)

        last_max = 0
        new_stack = []
        for i in range(len(stack) - 1, -1 , -1):
            i, h = stack[i]
            if last_max <= h:
                while new_stack:
                    idx, ht = new_stack.pop()
                    amount += min(last_max, h) - ht

            new_stack.append((i, h))
            last_max = max(last_max, h)


        return amount

            



            
