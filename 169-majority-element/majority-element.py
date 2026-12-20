from collections import defaultdict
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        l=defaultdict(int)
        for i in nums:
            l[i]+=1
        x=len(nums)/2
       # l=Counter(nums)
        for i,n in l.items():
            if n > x:
                return i
        return None

        