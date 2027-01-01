class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix=[0]
        max_value=0
        for i in gain:
            prefix.append(prefix[-1]+i)
        for i in prefix:
            max_value=max(max_value,i)
        return max_value
            
        
        