class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n=len(nums)
        closest=float("inf")

        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l,r=i+1,n-1
            while l<r:
                curr=nums[i]+nums[l]+nums[r]

                if abs(curr-target)<abs(closest-target):
                    closest=curr

                if curr==target:
                    return curr
                elif curr<target:
                    l+=1
                else:
                    r-=1
        return closest