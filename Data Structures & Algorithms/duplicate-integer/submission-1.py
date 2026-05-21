class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # note: the list IS NOT SORTED even though it is in the examples lol
        checked = set()
        for num in nums:
            if num in checked:
                return True
            else:
                checked.add(num)
        return False