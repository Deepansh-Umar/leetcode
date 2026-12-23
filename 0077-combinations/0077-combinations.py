class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res = []
        def backtrack(res,combo,n,k,start):
            
            if (len(combo)==k):
                
                res.append(combo.copy())
                return
            for i in range(start,n+1):
                if i in combo:
                    continue

                combo.append(i)
                backtrack(res,combo,n,k,i+1)
                combo.remove(i)
        backtrack(res,[],n,k,1)
        return res