class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        l = 0
        r = 0
        cnt = 0
        arr = [0] * 3
        while r < len(s):
            arr[ord(s[r]) - ord('a')] += 1
            while  arr[0] > 0 and arr[1] > 0 and arr[2] > 0:
                cnt += len(s) - r
                arr[ord(s[l]) - ord('a')] -= 1
                l += 1
            r += 1
        return cnt
            

        
        