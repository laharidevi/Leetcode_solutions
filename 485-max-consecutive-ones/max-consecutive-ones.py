class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        l = 0
        r = 0
        zeros = 0
        maxi = 0
        while r < len(nums):
            if nums[r] == 0:
                zeros += 1 
            if zeros == 0:
                maxi = max(maxi, r-l+1)
            else:
                while zeros > 0:
                    if nums[l] == 0:
                        zeros -= 1
                    l += 1 
            r += 1 
        return maxi

        