class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        stack = []
        cars = sorted(zip(position,speed), reverse=True)

        for i in range(len(cars)):
            pos, spd = cars[i]
            hours = (target - pos) / spd
            if stack and hours > stack[-1]:
                stack.append(hours)
            if not stack:
                stack.append(hours)
        return int(len(stack))
            

        