class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        answer = 0

        def backtrack(i, subset):
            nonlocal answer
            xorr = 0
            for num in subset:
                xorr ^= num
            answer += xorr

            for k in range(i, len(nums)):
                subset.append(nums[k])
                backtrack(k+1, subset)
                subset.pop()
        
        backtrack(0,[])
        return answer

