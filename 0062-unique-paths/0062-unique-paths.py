class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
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


        # dp = [[-1]*m]*n
        # print("dp", dp)


        dp = {}

        def recursion(row, col):
            # print("row", row, "col", col)
            if row == 0 and col == 0:
                return 1

            if row < 0 or col < 0:
                return 0

            # if dp[row][col] != -1:
            #     print("inside", row, col)
                # return dp[row][col]
                # return 1

            if (row, col) in dp:
                return dp[(row, col)]

            # print("left")
            left = recursion(row, col - 1)
            # print("right")
            right = recursion(row - 1, col)

            # dp[row][col] = left + right
            # print("dp", dp)
            # return dp[row][col]

            dp[(row, col)] = left + right
            return dp[(row, col)]

            # print(left, "+", right, "=", left + right)
            # return left + right

        return recursion(m - 1, n - 1)
