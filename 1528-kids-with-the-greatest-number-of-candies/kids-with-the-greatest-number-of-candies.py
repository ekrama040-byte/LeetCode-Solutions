class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        answer=[]

        for i in range(len(candies)):
            is_larger = True
            for cande in candies :
                if candies[i] + extraCandies < cande :
                    is_larger = False
                    break
                    
            answer.append(is_larger)
        return answer
        