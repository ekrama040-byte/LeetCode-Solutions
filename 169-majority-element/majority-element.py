from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        x=len(nums)/2
        l=Counter(nums)
        for i,n in l.items():
            if n > x:
                return i
        return None

        