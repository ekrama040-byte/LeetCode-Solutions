
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        l=len(nums)/3
        x={}
        for i in range(len(nums)):
            x[nums[i]]=x.get(nums[i],0)+1
        y=[]
        for i,n in x.items():
            if n > l:
                y.append(i)
        return y
         

        
        