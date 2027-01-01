class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        cols = len(obstacleGrid[0])
        rows = len(obstacleGrid)

        if obstacleGrid[0][0] == 1:
            return 0

        if rows == 1 and cols == 1:
            return 1

    # #Memoization
    #     dp = [[-1] * cols for _ in range(rows)]

    #     def recursion(row, col):
    #         if row == 0 and col == 0:
    #             return 1

    #         if row < 0 or row > rows or col < 0 or col > cols or obstacleGrid[row][col] == 1:
    #             return 0

    #         if dp[row][col] != -1:
    #             return dp[row][col]
            
    #         up = recursion(row, col - 1)
    #         left = recursion(row - 1, col)

    #         dp[row][col] = up + left
    #         return dp[row][col]
        
    #     return recursion(rows - 1, cols - 1)

    #Tabulation Method
        dp = [[0] * cols for _ in range(rows)]
        dp[0][0] = 1

        for row in range(rows):
            for col in range(cols):
                if row == 0 and col == 0:
                    continue
                else:
                    if obstacleGrid[row][col] != 1:
                        up = dp[row][col - 1]
                        left = dp[row - 1][col]
    
                        dp[row][col] = up + left

        return dp[-1][-1]