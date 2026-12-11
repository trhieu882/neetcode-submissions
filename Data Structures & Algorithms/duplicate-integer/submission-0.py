class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        results = set(nums)
        if len(results) < len(nums):
            return True
        else:
            return False