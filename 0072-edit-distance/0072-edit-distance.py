class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)

        dp = [[-1]*m for _ in range(n)]

        def recursion(i, j):
            if i < 0:
                return j+1
            elif j < 0:
                return i+1
            
            if dp[i][j] != -1:
                return dp[i][j]

            if word1[i] == word2[j]:
                dp[i][j] = recursion(i - 1, j - 1)
                return dp[i][j]

            dp[i][j] = 1 + min(
                recursion(i - 1, j),      # delete
                recursion(i, j - 1),      # insert
                recursion(i - 1, j - 1),  # replace
            )
            return dp[i][j]

        return recursion(n - 1, m - 1)