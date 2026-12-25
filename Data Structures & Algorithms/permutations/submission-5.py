class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sol , res = [], []
        used = set()
        def dfs():
            if len(sol) == len(nums):
                res.append(sol[:])
                return
            
            for i in range(len(nums)):
                if nums[i] not in used:
                    sol.append(nums[i])
                    used.add(nums[i])
                    dfs()
                    sol.pop()
                    used.remove(nums[i])
        
        dfs()
        return res

        