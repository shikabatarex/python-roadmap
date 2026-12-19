class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums_duplicate = set()
        for x in nums:
            if x in nums_duplicate:
                return True
            nums_duplicate.add(x)
        return False
            
