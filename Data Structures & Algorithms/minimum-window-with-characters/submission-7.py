class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s) or len(t) == 0:
            return ""

        window = {}
        countT = {}
        res = [-1, -1]    # [l, r]
        resLen = float('inf')     # len of valid sliding window

        for c in t:
            countT[c] = 1 + countT.get(c, 0)
        
        have, need = 0, len(countT)
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in countT and window[c] == countT[c]:
                have += 1 

            while have == need:
                if resLen > (r - l + 1):
                    resLen = r - l + 1
                    res = [l, r]

                window[s[l]] -= 1
                c = s[l]
                if c in countT and window[c] < countT[c]:
                    have -= 1
                l += 1
        l, r = res
        return s[l: r+1] if resLen != float('inf') else ""

                