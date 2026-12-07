class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        
        if n == 2:
            return max(nums)

        def recursion(arr):
            n = len(arr)

            if n == 1:
                return arr[0]

            if n == 2:
                return max(arr)     
       
            dp = [arr[0]]

            for i in range(1, n):
                one = max(arr[i], dp[i - 1])
                two = float("-inf")
                if i - 2 >= 0:
                    two = dp[i - 2] + arr[i]

                dp.append(max(one, two))

            print(dp)
            return max(dp[-1], dp[-2])    

        return max(recursion(nums[1:]), recursion(nums[:n - 1]))  


        # if len(nums) == 1:
        #     return nums[0]
        # if len(nums) == 2:
        #     return max(nums)
    
        # def recursion(arr):
        #     if len(arr) == 1:
        #         return arr[0]
        #     if len(arr) == 2:
        #         return max(arr)

        #     for i in range(1, len(arr) - 1):
        #         one = max(arr[i], dp[i - 1])
        #         two = float("-inf")
        #         if i - 2 >= 0:
        #             two = dp[i - 2] + arr[i]

        #         # print("one", one, "two", two)
        #         dp.append(max(one, two))
        #     # print("dp", dp)
        #     f = dp[-1]
        #     s = float("-inf")
        #     if len(dp) >= 2:
        #         s = dp[-2]
        #     return max(f, s)

        # dp = [nums[1]]
        # temp = nums[1:]
        # print("temp =", temp)
        # noStart = recursion(temp)
        # # print("dp = ", dp)


        # dp = [nums[0]]
        # temp = nums[:len(nums) - 1]
        # print("temp =", temp)
        # noEnd = recursion(temp)
        # # print("dp = ", dp)
        # return max(noStart, noEnd)
