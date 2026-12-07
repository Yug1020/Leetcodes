class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)

        if n == 1:
            return min(matrix[0])

        dp = {}
        
        def recursion(currInd, innerInd):
            print("currInd =", currInd, "innerInd =", innerInd)

            if currInd == 0:
                return matrix[currInd][innerInd]
            
            if (currInd, innerInd) in dp:
                return dp[(currInd, innerInd)]

            left = float("inf")
            if innerInd > 0:
                left = matrix[currInd][innerInd] + recursion(currInd - 1, innerInd - 1)
            
            strg = matrix[currInd][innerInd] + recursion(currInd - 1, innerInd)

            right = float("inf")
            if innerInd < len(matrix[currInd]) - 1:
                right = matrix[currInd][innerInd] + recursion(currInd - 1, innerInd + 1)

            dp[(currInd, innerInd)] = min(left, right, strg)
            return dp[(currInd, innerInd)]

        output = float("inf")
        for i in range(len(matrix[n - 1])):
            value = recursion(n - 1, i)
            output = min(output, value)
            print("output =", output)
        
        return output