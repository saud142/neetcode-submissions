class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        current = []

        def dfs(i,total):
           
            if total == target:
                result.append(current.copy())
                return
            if total > target or i >= len (nums):
                return 
            current.append(nums[i])
            dfs(i,total+nums[i])
            current.pop()
            dfs(i+1,total)
        dfs(0,0)    
        return result
                    
                    
        

        