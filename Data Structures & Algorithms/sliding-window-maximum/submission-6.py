class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        l = 0
        q = collections.deque()     # (idx, val)
        for r in range(len(nums)):
            while q and q[-1][1] < nums[r]:
                q.pop()
            q.append((r, nums[r]))
            if l > q[0][0]:
                q.popleft()
            if (r - l + 1) == k:
                res.append(q[0][1])
                l += 1
        return res

            

        