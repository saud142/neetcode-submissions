class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def dfs(opening,close,current):
            if opening == close == n :
                result.append(current)
                return
            if opening < n:
                dfs(opening+1,close,current + "(")   
            if close < opening:
                dfs(opening,close+1,current + ")")  
        dfs(0,0,"")           
        return result




        