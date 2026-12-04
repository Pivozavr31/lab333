def bfs_grid(grid: list[str], start: tuple[int, int]):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    queue = deque([(start[0], start[1], 0)])
    visited = {start}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    visited_count = 0
    while queue:
        r, c, dist = queue.popleft()
        visited_count += 1
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#' and (nr, nc) not in visited):
                visited.add((nr, nc)) #помечаем сразу при добавке чтобы не добавить повторно
                queue.append((nr, nc, dist + 1))
    return visited_count
grid=['...#','.#..','...#']
start=(0,0)
answer = bfs_grid(grid,start)
print(f'кол-во клеток: {answer}') 
