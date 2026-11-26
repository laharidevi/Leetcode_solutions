class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        cnt = 0
        arr = [-1] * 3
        for i in range(len(s)-1,-1,-1):
            arr[ord(s[i]) - ord('a')] = i
            if arr[0] != -1 and arr[1] > -1 and arr[2] > -1:
                cnt +=  len(s) - max(arr)
        return cnt

       