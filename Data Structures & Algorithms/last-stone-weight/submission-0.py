class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            y = stones.pop(-1)
            x = stones.pop(-1)
            if x != y:
                stones.append(y-x)
        if stones:
            return stones[0]      
        return 0      

            
                
                