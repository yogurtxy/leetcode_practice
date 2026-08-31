from typing import List
class Solution:
    def __init__(self):
        self.res = []
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        visited = [[0 for _ in range(n)] for _ in range(n)]
        tmp = [['.' for _ in range(n)] for _ in range(n)]
        self.bfs(0, n, visited, tmp)

        return self.res 

    def bfs(self, row, n, visited, tmp):
        # if row > n:
        #     return 
        if row == n:
            self.res.append([''.join(tmp_row) for tmp_row in tmp])
            return 
        
        for col in range(n):
            if not visited[row][col]:
                print(row, col, visited)
                tmp[row][col] = 'Q'
                visited[row] = [visited[row][j]+1 for j in range(n)]
                for k in range(row, n):
                    visited[k][col] += 1
                    if col + (k-row)  < n: 
                        visited[k][col+k-row] += 1 
                    if col - (k-row) >= 0:
                        visited[k][col-k+row] += 1 
                print(visited)
                self.bfs(row+1, n, visited, tmp)

                tmp[row][col] = '.'
                visited[row] = [visited[row][j]-1 for j in range(n)]
                for j in range(row, n):
                    visited[j][col] -= 1
                    if col + (j-row) < n:
                        visited[j][col+j-row] -= 1 
                    if col - j  + row >= 0:
                        visited[j][col-j + row] -= 1 
            

if __name__ == "__main__":
    s = Solution()
    n = 4
    print(s.solveNQueens(n))
