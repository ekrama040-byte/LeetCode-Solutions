class Solution:
    def finalString(self, s: str) -> str:
        chars=list(s)
        letter= 'i'
        result=[]
        
        for i in range(len(chars)):
            if chars[i] != letter:
                result.append(chars[i])
            else: 
                i=0
                j = len(result)-1
                while ( i < j):
                    temp=result[i]
                    result[i] = result[j]
                    result[j] = temp
                    i+=1
                    j-=1
            
            

        return "".join(result)

        