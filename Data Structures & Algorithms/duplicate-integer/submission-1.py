class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        results = set(nums)
        
        return len(results) < len(nums)