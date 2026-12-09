class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # different order of traversal
        stack = []
        fleet = [] # p, s
        for i in range(len(position)):
            fleet.append((position[i], speed[i]))
        
        fleet.sort(reverse=True)
        for p, s in fleet:
            time = (target - p) / s
            if stack and stack[-1] >= time:
                continue
            stack.append(time)
        return len(stack)