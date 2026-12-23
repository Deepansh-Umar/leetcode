class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        path = []

        def backtrack(res,path,cl,ol,n):
            if(ol+cl == 2*n):
                res.append("".join(path))
                return
            if(ol>cl):
                backtrack(res,path+[')'],cl+1,ol,n)
            if(ol<n):
                backtrack(res,path+['('],cl,ol+1,n)

        backtrack(res,path,0,0,n)
        return res