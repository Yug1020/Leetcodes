class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        
        if n == 2:
            return max(nums)

        dp = [nums[0]]

        for i in range(1, n):
            one = max(nums[i], dp[i - 1])
            two = float("-inf")
            if i - 2 >= 0:
                two = dp[i - 2] + nums[i]

            dp.append(max(one, two))

        print(dp)
        return max(dp[-1], dp[-2])


        # def recursion(ind):
        #     print("ele", nums[ind])
        #     if ind == 0:
        #         return nums[0]

        #     if ind < 0:
        #         return float("inf")
            
        #     if ind in dp:
        #         return dp[ind]
            
        #     adj = recursion(ind - 1)
        #     nonAdj = float("-inf")
        #     if ind - 2 >= 0:
        #         nonAdj = recursion(ind - 2)
            
        #     print("adj =", adj, "nonAdj =", nonAdj)
        #     dp[ind] = max(adj, nums[ind] + nonAdj)
        #     print("dp =", dp)
        #     return dp[ind]

        # return recursion(n - 1)