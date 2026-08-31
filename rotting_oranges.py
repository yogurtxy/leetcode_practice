from collections import deque
from typing import List

# class Solution:
#     def __init__(self):
#         self.ret = 0
#         self.bad_oranges = deque([])

#     def orangesRotting(self, grid: List[List[int]]) -> int:
#         m = len(grid)
#         n = len(grid[0])

#         good_oranges = []
#         visited = [[False for _ in range(n)] for _ in range(m)]
#         for i in range(m):
#             for j in range(n):
#                 if grid[i][j] == 2:
#                     self.bad_oranges.append([i, j])
#                 if grid[i][j] == 1:
#                     good_oranges.append([i, j])
        
#         while len(self.bad_oranges) > 0:
#             cur = self.bad_oranges.popleft()
#             self.bfs(grid, cur[0], cur[1], visited)


#         for orange in good_oranges:
#             if grid[orange[0]][orange[1]] == 1:
#                 return -1
#         return self.ret

#     def bfs(self, grid, i, j, visited):
#         if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
#             return 
#         if grid[i][j] == 0 and visited[i][j]:
#             return 
#         if grid[i][j] == 1:
#             self.ret += 1
#         grid[i][j] = 2 
#         visited[i][j] = True
#         if i+1 < len(grid) and not visited[i+1][j]:
#             self.bad_oranges.append([i+1, j])
#         if i-1 >= 0 and not visited[i-1][j]: 
#             self.bad_oranges.append([i-1, j])
#         if j+1 < len(grid[0]) and not visited[i][j+1]:
#             self.bad_oranges.append([i, j+1])
#         if j-1 >= 0 and not visited[i][j-1]:
#             self.bad_oranges.append([i, j-1])

        # self.bfs(grid, i+1, j, visited)
        # self.bfs(grid, i-1, j, visited)
        # self.bfs(grid, i, j + 1, visited)
        # self.bfs(grid, i, j - 1, visited)

class Solution:

    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        res = 0
        visited = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and grid[i][j] == 2:
                    grid, visited = self.rot(grid, visited, i, j)

        for i in range(m):
            for j in range(n):
                res = max(res, visited[i][j])
                if grid[i][j] == 1:
                    return -1
        return 0 if res == 0 else res-1

    def rot(self, grid, visited, i, j):
        m = len(grid)
        n = len(grid[0])
        if i >= 0 and i < m and j >= 0 and j < n:
            if grid[i][j] != 0: 
                if grid[i][j] == 2:
                    visited[i][j] = 1
                if grid[i][j] == 1:
                    grid[i][j] = 2 
                    neighbors = self.get_neighbors(grid, visited, i, j)
                    visited[i][j] = 1 + min(neighbors) if neighbors else 0
                grid, visited = self.rot(grid, visited, i+1, j)
                grid, visited = self.rot(grid, visited, i-1, j)
                grid, visited = self.rot(grid, visited, i, j+1)
                grid, visited = self.rot(grid, visited, i, j-1)
        return grid, visited

    def get_neighbors(self, grid, visited, i, j):
        m = len(grid)
        n = len(grid[0])
        neighbors = []
        if i+1 < m and grid[i+1][j] == 2:
            neighbors.append(visited[i+1][j])
        if i-1 >= 0 and grid[i-1][j] == 2 :
            neighbors.append(visited[i-1][j])
        if j+1 < n and grid[i][j+1] == 2:
            neighbors.append(visited[i][j+1])
        if j-1 >= 0 and grid[i][j-1] == 2:
            neighbors.append(visited[i][j-1])
        return neighbors

if __name__ == '__main__':
    solution = Solution()
    grid = [[2,1,1],[1,1,0],[0,1,1]]
    print(solution.orangesRotting(grid))