from typing import List

class Solution:
    def __init__(self):
        self.ret = 0

    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])

        visited = [[False for _ in range(n)] for _ in range(m)]
        
        print(m, n)
        print(visited)
        for i in range(m):
            for j in range(n):
                # print(i, j)
                if visited[i][j] or grid[i][j] == '0':
                    continue
                self.ret += 1
                self.dfs(grid, i, j, visited)
        
        return self.ret
        
    def dfs(self, grid, i, j, visited):
        if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
            return 
        print(len(grid), len(grid[0]))
        print(i, j)
        if visited[i][j] or grid[i][j] == '0':
            return 
                
        visited[i][j] = True 
        self.dfs(grid, i+1, j, visited)
        self.dfs(grid, i-1, j, visited)
        self.dfs(grid, i, j + 1, visited)
        self.dfs(grid, i, j - 1, visited)
        # visited[i][j] = False

if __name__ == '__main__':
    solution = Solution()
    # s = "abcabcbb"
    # grid = [["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]
    grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]
    print(solution.numIslands(grid))