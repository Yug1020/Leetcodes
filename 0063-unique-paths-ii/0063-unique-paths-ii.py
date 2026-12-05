class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        if obstacleGrid == [[1]]:
            return 0

        row = len(obstacleGrid)
        col = len(obstacleGrid[0])

        dp = {}

        def recursion(row, col):
            if row == 0 and col == 0 and obstacleGrid[0][0] != 1:
                return 1

            if obstacleGrid[row][col] == 1:
                return 0
            
            if row < 0 or col < 0:
                return 0
            
            if (row, col) in dp:
                return dp[(row, col)]

            up = recursion(row - 1, col)
            left = recursion(row, col - 1)

            dp[(row, col)] = up + left
            return dp[(row, col)]

        return recursion(row - 1, col - 1)