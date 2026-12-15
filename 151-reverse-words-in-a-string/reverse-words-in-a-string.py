# class Solution:
#     def reverseWords(self, s: str) -> str:
#         answer=[]
#         i=len(s)-1
#         while i >= 0:
#             end=i
#             start = i
#             if s[i]==" ":
#                 i-=1
#                 continue
#             while start>=0 and s[start]!=0:
#                 start-=1
#             answer.append(s[start+1:end+1])
#             i-=start

class Solution:
    def reverseWords(self, s: str) -> str:
        answer = []
        i = len(s) - 1
        
        while i >= 0:
            # Skip any extra spaces
            if s[i] == " ":
                i -= 1
                continue
                
            end = i
            start = i
            
            # Walk start backward until a space or the beginning of the string
            while start >= 0 and s[start] != " ":
                start -= 1
                
            # Grab the word (from start + 1 up to end + 1)
            answer.append(s[start + 1 : end + 1])
            
            # Jump i to just before the space we just found
            i = start - 1
            
        return " ".join(answer)


        

 