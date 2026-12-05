class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        res = 0
        maxL = height[l]
        maxR = height[r]

        while l < r:
            if maxL <= maxR:
                l += 1
                water = maxL - height[l] 
                if water > 0:
                    res += water
                maxL = max(maxL, height[l])
            else:
                r -= 1
                water = maxR - height[r]
                if water > 0:
                    res += water
                maxR = max(maxR, height[r])
        return res
