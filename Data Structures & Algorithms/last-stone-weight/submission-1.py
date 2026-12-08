class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)
            diff = stone1-stone2
            heapq.heappush(stones, diff)
        
        #stones.append(0)
        return abs(stones[0])


            
