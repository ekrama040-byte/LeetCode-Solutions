class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        max_one=0
        zeros=0
        left=0
        arr=[]
        for right in range(len(nums)):
            if nums[right]==0:
                zeros+=1
            while (zeros>1):
                if nums[left]==0:
                    zeros-=1
                left+=1
            max_one=max(max_one,right-left)
        return max_one
                

        

        

               
        