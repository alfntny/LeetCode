class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        a=nums.copy()
        nums.sort()
        lim=nums[-2]*2
        largest=nums[-1]
        maxofi=a.index(largest)
        if largest>=lim:
            return maxofi
        return -1