from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque() # (row, col, minutes)
        rows = len(grid)
        cols = len(grid[0])
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i, j, 0))

        max_mins = 0  
        dirs = {(-1, 0), (1, 0), (0, -1), (0, 1)}          
        while queue:
            row, col, minute = queue.popleft()
            max_mins = max(max_mins, minute)
            for dir in dirs:
                next_row = row + dir[0]
                next_col = col + dir[1]
                if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] == 1:
                    grid[next_row][next_col] = 2
                    queue.append((next_row, next_col, minute + 1))
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1
        return max_mins
        
            

        