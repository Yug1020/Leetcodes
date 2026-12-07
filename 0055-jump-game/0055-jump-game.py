class Solution:
    def canJump(self, nums: list[int]) -> bool:
        # n = len(nums)

        # if n == 1:
        #     return True
        
        # dp = {}
        
        # def recursion(ind):
        #     if ind >= n - 1:
        #         return True
            
        #     if nums[ind] == 0:
        #         return False

        #     if ind in dp:
        #         return dp[ind]
            
        #     for i in range(nums[ind]):
        #         i += 1
        #         value = recursion(ind + i)
        #         dp[ind] = False
        #         if value == True:
        #             return True

        # output = recursion(0)
        # if output == True:
        #     return True
        # else:
        #     return False

        n = len(nums)

        if n == 1:
            return True

        reach = 0

        for ind in range(n):
            print("reach =", reach, "ind =", ind)
            if reach >= n - 1:
                return True
            
            if ind > reach:
                return False
            
            if ind + nums[ind] > reach:
                reach = ind + nums[ind]
        
        