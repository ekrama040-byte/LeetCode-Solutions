class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merge=[]
        for i in range (min(len(word1),len(word2))):
            merge.append(word1[i])
            merge.append(word2[i])
        if len(word1)>len(word2):
            merge.append(word1[min(len(word1),len(word2)): ])
        else:
            merge.append(word2[min(len(word1),len(word2)): ])
        return "".join(merge)



