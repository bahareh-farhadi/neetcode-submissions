from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque() # (row, col, dist)
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    queue.append((i, j, 0))
        dirs = {(-1, 0), (1, 0), (0, -1), (0, 1)}
        while queue:
            row, col, dist = queue.popleft()
            for dir in dirs:
                next_row = row + dir[0]
                next_col = col + dir[1]
                if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] != -1:
                    
                    if dist + 1 < grid[next_row][next_col]:
                        queue.append((next_row, next_col, dist + 1))
                        grid[next_row][next_col] = dist + 1
        


                

        