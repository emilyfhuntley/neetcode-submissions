class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Add each value to hash map (dictionary)
        vals = {}
        for num in nums:
            if vals.get(num):
                return True
            vals[num] = 1
        return False