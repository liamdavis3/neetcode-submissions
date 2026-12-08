class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i, subset):
            nonlocal res
            res.append(subset.copy())
            for k in range(i, len(nums)):
                subset.append(nums[k])
                backtrack(k+1, subset)

                subset.pop()


        backtrack(0, [])
        return res