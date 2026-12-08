class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        l = 0
        count = 0
        maxi = 0
        for i in range(len(s)):
            count += abs(ord(s[i]) - ord(t[i]))
            while count > maxCost:
                count -= abs(ord(s[l]) - ord(t[l]))
                l += 1
            maxi = max(maxi, i-l+1)
        return maxi
        