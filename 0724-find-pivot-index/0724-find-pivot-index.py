class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        tot=sum(nums)
        lt=0
        for i in range(len(nums)):
            rt=tot-lt-nums[i]
            if(rt==lt):
                return i
            lt+=nums[i]
        return -1