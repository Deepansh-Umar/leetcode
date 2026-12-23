class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        res = []
        flag = [False]*len(nums)
        nums.sort()
        def backtrack(flag, nums,res,path):
            if (len(path)==len(nums) and tuple(path) not in res):
                res.append(tuple(path.copy()))
                return
            for i in range(len(nums)):
                if flag[i]:
                    continue
                path.append(nums[i])
                flag[i] = True
                backtrack(flag,nums,res,path)
                flag[i] = False
                path.pop(-1)
        backtrack(flag,nums,res,[])
        return res