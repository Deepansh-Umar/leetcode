class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res = []
        l = list(s)
        s1 = {'1','2','3','4','5','6','7','8','9','0'}
        def backtrack(res,l,start,path):
            if len(path)==len(l):
                res.append(path.copy())
                return
            if l[start] in s1:
                backtrack(start + 1, path + [l[start]])
            else:
                backtrack(start + 1, path + [l[start].lower()])
                backtrack(start + 1, path + [l[start].upper()])
        backtrack(res,l,0,[])

        return res
            

























class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res = []
        l = list(s)

        def backtrack(start, path):
            if start == len(l):
                res.append(''.join(path))
                return

            if l[start].isdigit():
                backtrack(start + 1, path + [l[start]])
            else:
                backtrack(start + 1, path + [l[start].lower()])
                backtrack(start + 1, path + [l[start].upper()])

        backtrack(0, [])
        return res