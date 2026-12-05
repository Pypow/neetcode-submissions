class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)-2):    # Not -3 here
            if i > 0 and nums[i] == nums[i-1]: # eliminate duplicates
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]: # eliminate duplicates
                        l += 1
                if l < r and total > 0:
                    r -= 1
                if l < r and total < 0:
                    l += 1
        return res
