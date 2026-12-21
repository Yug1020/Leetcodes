class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        dp = [[[-1] * cols for _ in range(cols)] for _ in range(rows)]

        # print(dp)

        def recursion(row, col1, col2):
            # print(row, col1, col2)
            if col1 < 0 or col2 >= cols or col1 >= cols or col2 < 0:
                return float("-inf")
            
            if row == rows - 1:
                if col1 == col2:
                    return grid[row][col1]
                else:
                    return grid[row][col1] + grid[row][col2]  

            if col1 == col2:
                cherryOnSquare = grid[row][col1]
            else:
                cherryOnSquare = grid[row][col1] + grid[row][col2]

            if dp[row][col1][col2] != -1:
                return dp[row][col1][col2]

            maxi = float("-inf")
                
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if col1 == col2:
                        path = recursion(row + 1, col1 + i, col2 + j)
                    else:
                        path = recursion(row + 1, col1 + i, col2 + j)

                    result = path + cherryOnSquare

                    maxi = max(maxi, result)

                    dp[row][col1][col2] = maxi
            
            return dp[row][col1][col2]

        return recursion(0, 0, cols - 1)