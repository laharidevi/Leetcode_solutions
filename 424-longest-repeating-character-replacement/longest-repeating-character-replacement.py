class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        maxi = 0
        count = {}
        maxcount = 0
        while r < len(s):
            if s[r] not in count:
                count[s[r]] = 1
            else:
                count[s[r]] += 1
            maxi = max(maxi, count[s[r]])
            while r-l+1 - maxi > k:
                count[s[l]] -= 1
                l += 1
            maxcount = max(maxcount, r-l+1)
            r += 1
        return maxcount
        