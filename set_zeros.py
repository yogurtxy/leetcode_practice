from typing import List

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        m = len(matrix)
        n = len(matrix[0])

        row_visited = [0] * m 
        col_visited = [0] * n

        visited = [[0 for _ in range(n)] for _ in range(m)]

        for i in range(m):
            for j in range(n):
                if not visited[i][j]:
                    print(f"i: {i}, j: {j}, matrix: {matrix}")
                    print(f"row_visited: {row_visited}, col_visited: {col_visited}")
                    print(f"visited: {visited}")
                    if not row_visited[i] and matrix[i][j]==0:
                        # print(f"set row i: {i}, col j: {j}")
                        for k in range(n):
                            matrix[i][k] = 0
                            visited[i][k] = 1
                        row_visited[i] = 1
                    
                    if not col_visited[j] and matrix[i][j]==0:
                        for l in range(m):
                            matrix[l][j] = 0
                            visited[l][j] = 1
                        col_visited[j] = 1
        
                visited[i][j] = 1

if __name__ == '__main__':
    solution = Solution()
    matrix = [[1,1,1],[1,0,1],[1,1,1]]
    solution.setZeroes(matrix)
    print(matrix)