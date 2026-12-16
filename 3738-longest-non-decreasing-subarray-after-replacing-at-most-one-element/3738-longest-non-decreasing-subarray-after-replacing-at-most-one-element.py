class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        left=[1]*len(nums)
        n=len(nums)
        right=[1]*len(nums)
        for i in range(1,n):
            if nums[i-1]<=nums[i]:
                left[i]=left[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                right[i]=right[i+1]+1
        maxi=max(left)
        for i in range(n):
            l=left[i-1] if i>0 else 0
            r=right[i+1] if i<n-1 else 0
            maxi=max(maxi,l+1,r+1)
            if i<0 or i<n-1:
                if nums[i-1] <= nums[i+1]:
                    maxi = max(maxi, l+1+r)
    
        return maxi
