class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False
        s = set(nums)
        if len(s) == len(nums):
            return False
        else:
            return True
        