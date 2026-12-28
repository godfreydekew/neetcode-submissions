class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Change list to a set 
        # Check if they have the have the same length 
        new_set = set(nums)
        return len(new_set) != len(nums)
        