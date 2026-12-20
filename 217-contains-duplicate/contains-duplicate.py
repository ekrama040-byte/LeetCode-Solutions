from collections import Counter
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        x=Counter(nums)
        for v in x.values():
            if v > 1:
                return True
        return False

        