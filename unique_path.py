class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n)] for _ in range(m)]

        dp[0][1:n] = [1 for _ in range(1, n)]

        dp[1:m][0] = [1 for _ in range(1, m)]
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        
        print(dp)
        
        return dp[m-1][n-1]


if __name__ == '__main__':
    solution = Solution()

    m = 3 
    n = 7
    print(solution.uniquePaths(m, n))