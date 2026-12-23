class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []
        def backtrack(nums,path,res):
            if len(path)==len(nums):
                res.append(path.copy())
                return
            for i in nums:
                if i in path:
                    continue
                path.append(i)
                backtrack(nums,path,res)
                path.remove(i)

        backtrack(nums,path,res)
        return res

