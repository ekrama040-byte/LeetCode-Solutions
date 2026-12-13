class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1)!=len(word2):
            return False 
        prevHash1={}
        prevHash2={}
        for ch in word1:
            if ch not in prevHash1:
                prevHash1[ch] = 1
            else:
                prevHash1[ch]+=1
        for char in word2:
            if char not in prevHash2:
                prevHash2[char]=1
            else:
                prevHash2[char]+=1
        return prevHash1.keys()==prevHash2.keys() and sorted(prevHash1.values())==sorted(prevHash2.values())




            



        

        