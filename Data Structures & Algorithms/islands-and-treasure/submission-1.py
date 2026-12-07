class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        delta = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        INF = 2147483647
        rows, cols = len(grid), len(grid[0])
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))                       # start from every treasure
        dist = 0
        while q:
            dist += 1
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in delta:
                    nr, nc = r + dr, c + dc
                    if nr >= 0 and nc >= 0 and nr < len(grid) and nc < len(grid[0]) and grid[nr][nc] == INF:   # in bounds, unvisited land
                        grid[nr][nc] = dist
                        q.append((nr, nc))
        

                