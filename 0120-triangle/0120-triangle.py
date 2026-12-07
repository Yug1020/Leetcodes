class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
    #Tabular Form
        n = len(triangle)

        dp = {}

        def recursion(currInd, innerInd):
            # print("currInd", currInd, "innerInd", innerInd)

            if currInd == 0:
                return triangle[0][0]       

            if (currInd, innerInd) in dp:
                return dp[(currInd, innerInd)]

            if len(triangle[currInd]) > innerInd:
                same = triangle[currInd][innerInd] + recursion(currInd - 1, innerInd)
            else:
                same = triangle[currInd][-1] + recursion(currInd - 1, innerInd)

            minus = float("inf")
            if innerInd > 0 and len(triangle[currInd]) > innerInd:
                # print("inside innerInd =", innerInd)
                # print("len =", len(triangle[currInd]), "currInd =", currInd)
                minus = triangle[currInd][innerInd] + recursion(currInd - 1, innerInd - 1)
            elif innerInd > 0:
                minus = triangle[currInd][-1] + recursion(currInd - 1, innerInd - 1)

            # print("same =", same, "minus =", minus)
            dp[(currInd, innerInd)] = min(same, minus)
            return dp[(currInd, innerInd)]

        output = float("inf")
        for i in range(len(triangle[n - 1])):
            # print("i =", i)
            value = recursion(n - 1, i)
            output = min(value, output)
            # print("output =", output)

        return output