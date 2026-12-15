class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        l = 0
        r = k-1
        sums = 0
        maxi = 0
        for i in range(l,r+1):
            sums += nums[i]
        maxi = sums
        while r < len(nums)-1:
            sums -= nums[l]
            l += 1
            r += 1
            sums += nums[r]
            maxi = max(sums, maxi)
        return maxi / k
       