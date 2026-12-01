class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        fresh = 0
        dq = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    dq.append((i, j))

                if grid[i][j] == 1:
                    fresh += 1
        
        if fresh == 0:
            return 0
        
        minutes = 0
        while dq:
            minutes += 1
            for _ in range(len(dq)):
                oj = dq.popleft()
                r = oj[0]
                c = oj[1]

                if self.validCell(grid, r - 1, c):
                    dq.append((r-1, c))
                    fresh -= 1
                    grid[r-1][c] = 2
                if self.validCell(grid, r + 1, c):
                    dq.append((r+1, c))
                    fresh -= 1
                    grid[r+1][c] = 2
                if self.validCell(grid, r, c-1):
                    dq.append((r, c-1))
                    fresh -= 1
                    grid[r][c-1] = 2
                if self.validCell(grid, r, c+1):
                    dq.append((r, c+1))
                    fresh -= 1
                    grid[r][c+1] = 2
        if fresh != 0:
            return -1
        return minutes - 1
    
    def validCell(self, grid: List[List[int]], row: int, col: int) -> bool:
        return row >= 0 and row < len(grid) and col >= 0 and col < len(grid[0]) and grid[row][col] == 1