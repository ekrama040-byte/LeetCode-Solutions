
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        l={}

        for i in nums:
            l[i]=l.get(i,0)+1
        x=len(nums)/2
       # l=Counter(nums)
        for i,n in l.items():
            if n > x:
                return i
        return None

        