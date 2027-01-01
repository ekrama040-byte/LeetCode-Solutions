class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels=("a","e","i","o","u")
        t=s[:k]
        current_num=0

        # for i in range(len(t)):
        #     if t[i] in vowels:
        #         current_num+=1
        current_num=sum(1 for i in range(len(t)) if t[i] in vowels)
        max_num=current_num
        for right in range(k,len(s)):
            if s[right] in vowels:
                current_num+=1
            if s[right-k] in vowels:
                current_num-=1
            max_num=max(current_num,max_num)
        return max_num
        
        
#         t=Counter(s[:k])
#         max_vowels=0
    
#         for keys,values in t.items():
#             if keys in vowels:
#                 max_vowels+=values

#         for right in range(k,len(s)):
#             t[s[right]]+=1
#             old=s[right-k]
#             t[old]-=1
#             if t[old]==0:
#                 del t[old]
#             current_value=0
#             for keys,values in t.items():
#                 if keys in vowels:
#                     current_value+=values 
#             max_vowels=max(current_value,max_vowels)
#         return max_vowels

            

        # first=s[:k]
        # max_vowel=0
        # left=0
        # for right in range(k,len(s)):
        #     first.append[s[right]]
        #     first.pop[right-k]
        #     for j in first:
        #         if j in vowels:
        #             max_vowel+=1
        #     max_vowel=max(max_vowel,)
