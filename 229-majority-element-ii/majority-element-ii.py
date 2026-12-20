from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        l=len(nums)/3
        x=Counter(nums)
        y=[]
        for i,n in x.items():
            if n > l:
                y.append(i)
        return y
         

        
        