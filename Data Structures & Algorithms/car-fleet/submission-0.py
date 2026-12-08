class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for p, s in sorted(zip(position, speed), key=lambda i: i[0]):
            stack.append((target - p) / s)

        fleet = 1
        last_time = stack[-1]
        while stack:
            time = stack.pop()
            if time > last_time:
                fleet += 1
                last_time = time


        return fleet
