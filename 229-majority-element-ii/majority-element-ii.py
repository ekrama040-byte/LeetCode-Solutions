
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        l=len(nums)/3
        x={}
        for i in (nums):
            x[i]=x.get(i,0)+1
        y=[]
        for i,n in x.items():
            if n > l:
                y.append(i)
        return y
         

        
        