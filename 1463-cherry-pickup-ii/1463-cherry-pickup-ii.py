class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        # print("grid", grid)
        
        row = len(grid)
        col = len(grid[0])

        # dp = [[[-1]*row for _ in range(col)] for _ in range(col)]

        dp = {}

        # print(dp)

        def recursion(row, col1, col2):
            # if col1 >= 0 and col2 < col and col1 < col and col2 >= 0:
                # print("robo one is on:-", row, col1, "val:-", grid[row][col1], "robo two is on:- ", row, col2, "val:-", grid[row][col2])

            if col1 < 0 or col2 >= col or col1 >= col or col2 < 0 or row >= len(grid):
                # print("out of bound")
                return float("-inf")

            if row == len(grid) - 1:
                # print("inside first eadge check")

                if col1 == col2:
                    # print("grid[row][col]", grid[row][col1])
                    return grid[row][col1] 
                else:
                    # print("returning", grid[row][col1] + grid[row][col2])
                    return grid[row][col1] + grid[row][col2]

            # if dp[row][col1][col2] != -1:
            #     return dp[row][col1][col2]

            if (row, col1, col2) in dp:
                return dp[(row, col1, col2)]

            maxi = float("-inf")

            if col1 == col2:
                cherry = grid[row][col1]
            else:
                cherry = grid[row][col1] + grid[row][col2]


            for i in range(-1, 2):
                for j in range(-1, 2):
                    path = recursion(row + 1, col1 + i, col2 + j)


                    selec = path + cherry

                    # print("path", path)
                    maxi = max(maxi, selec)
                    # print("maxi", maxi)

                    # dp[row][col1][col2] = maxi

                    # print("saving:-", maxi)

            
            dp[(row, col1, col2)] = maxi

            # return dp[row][col1][col2]
            return dp[(row, col1, col2)]

        output = recursion(0, 0, col - 1)

        if output == float("-inf"):
            return 0
        else:
            return output
