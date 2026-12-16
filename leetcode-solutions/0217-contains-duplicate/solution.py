class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        dup_set = set(nums)
        return len(dup_set) < len(nums) 
