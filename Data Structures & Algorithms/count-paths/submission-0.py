class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp=[[0]*n for _ in range(m)]

        for i in range(m):
            dp[i][0]=1
        for j in range(n):
            dp[0][j]=1

        for i in range(1,m):
            for j in range(1,n):
                up=dp[i-1][j]
                down=dp[i][j-1]

                dp[i][j]=up+down
        return dp[m-1][n-1]
        