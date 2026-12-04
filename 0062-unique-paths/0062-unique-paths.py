class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m == 1 and n == 1:
            return 1

        def fibonacci(n):
            if n <= 1:
                return n

            ans = n * fibonacci(n - 1)

            return ans


        total_steps = (n - 1) + (m - 1)

        num = fibonacci(total_steps)

        if m - 1 > 0 and n - 1 > 0:
            deno = fibonacci(m - 1) * fibonacci(n - 1)
        elif (m - 1) <= 0 and (n - 1) <= 0:
            deno = 1
        elif (m - 1) <= 0 and (n - 1) > 0:
            deno = fibonacci(n - 1)
        elif (n - 1) <= 0 and (m - 1) > 0:
            deno = fibonacci(m - 1)

        ans = num // deno

        return ans