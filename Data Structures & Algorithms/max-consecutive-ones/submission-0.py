class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        c=0
        m=c
        for i in range(len(nums)):
            if nums[i]==1:
                c+=1
                m=max(c,m)
            else:
                c=0
                m=max(c,m)
        return m