class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
    
    #mathmatical solution
        # if m == 1 and n == 1:
        #     return 1

        # def fibonacci(n):
        #     if n <= 1:
        #         return n

        #     ans = n * fibonacci(n - 1)

        #     return ans

        # total_steps = (n - 1) + (m - 1)

        # num = fibonacci(total_steps)

        # if m - 1 > 0 and n - 1 > 0:
        #     deno = fibonacci(m - 1) * fibonacci(n - 1)
        # elif (m - 1) <= 0 and (n - 1) <= 0:
        #     deno = 1
        # elif (m - 1) <= 0 and (n - 1) > 0:
        #     deno = fibonacci(n - 1)
        # elif (n - 1) <= 0 and (m - 1) > 0:
        #     deno = fibonacci(m - 1)

        # ans = num // deno

        # return ans


    # #dp approach (top-bottom approach)

    #     dp = {}
    #     # dp = [[-1] * n for _ in range(m)]

    #     def recursion(row, col):
    #         if row == 0 and col == 0:
    #             return 1

    #         if row < 0 or col < 0:
    #             return 0

    #         # if dp[row][col] != -1:
    #         #     return dp[row][col]

    #         if (row, col) in dp:
    #             return dp[(row, col)]

    #         left = recursion(row, col - 1)
    #         right = recursion(row - 1, col)

    #         # dp[row][col] = left + right
    #         # # print("dp", dp)
    #         # return dp[row][col]

    #         dp[(row, col)] = left + right
    #         return dp[(row, col)]

    #     return recursion(m - 1, n - 1)

    #dp approach (bottom-up approach)

        dp = [[0] * n for _ in range(m)]

        for row in range(m):
            for col in range(n):
                if row == 0 and col == 0:
                    dp[0][0] = 1
                else:
                    up = dp[row - 1][col] if row > 0 else 0
                    left = dp[row][col - 1] if col > 0 else 0
                    dp[row][col] = up + left

        return dp[m - 1][n - 1]
