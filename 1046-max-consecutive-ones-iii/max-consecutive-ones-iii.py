class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxw=0
        numz=0
        l=0
        for i in range(len(nums)):
            if nums[i]==0:
                numz+=1
            while numz>k:
                if nums[l]==0:
                    numz-=1
                l+=1
            maxw=max(maxw,i-l+1)
        return maxw