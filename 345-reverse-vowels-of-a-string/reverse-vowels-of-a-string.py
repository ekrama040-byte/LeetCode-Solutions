class Solution:
    def reverseVowels(self, s: str) -> str:
        chars=list(s)
        vowel = ("a","e","i","o","u","A","E","I","O","U")
        i = 0
        j = len(s) -1 
        
        while(i<j):
            if chars[i]  not in vowel:
                i+=1
                continue
            if chars[j] not in vowel:
                j-=1
                continue
            temp= chars[i]
            chars[i]=chars[j] 
            chars[j]= temp
            i+=1
            j-=1

    
        return "".join(chars)
                


        