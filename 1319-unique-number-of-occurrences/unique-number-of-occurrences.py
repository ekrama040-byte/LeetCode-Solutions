class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        prevHash={}
        counts=list()
        setig=set()
        for i , n in enumerate(arr):
            if n  not in prevHash:
                prevHash[n]=1
                
            prevHash[n]+=1
        for count in prevHash.values():
            counts.append(count)
            setig.add(count)
            if len(counts)!=len(setig):
                return False
        return True

        



            

            

        