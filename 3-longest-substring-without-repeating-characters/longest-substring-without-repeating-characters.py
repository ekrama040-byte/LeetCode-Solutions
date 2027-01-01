class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len=0
        window=[]
        for right in range(len(s)):
            while s[right] in window:
                window.pop(0)
            window.append(s[right])
            max_len = max(len(window), max_len)
        return max_len 
               





            

        