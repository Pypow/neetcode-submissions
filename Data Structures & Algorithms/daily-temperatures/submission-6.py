class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  # (idx, temp)
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][1]:
                idx, val = stack.pop()
                res[idx] = i - idx
                continue
            stack.append((i, temperatures[i]))
        return res


