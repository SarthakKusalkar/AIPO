from collections import deque

grid = [
    [0,0,0,0],
    [1,1,0,1],
    [0,0,0,0],
    [0,1,1,0]
]

start = (0,0)
goal = (3,3)

def bfs():
    q = deque([[start]])
    visited = {start}
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    while q:
        path = q.popleft()
        r, c = path[-1]

        if (r,c) == goal:
            print("Path Found:", path)
            return

        for dr, dc in directions:
            nr, nc = r+dr, c+dc

            if (0 <= nr < 4 and 0 <= nc < 4
                and grid[nr][nc] == 0
                and (nr,nc) not in visited):

                visited.add((nr,nc))
                q.append(path + [(nr,nc)])

    print("No Path Found")

bfs()
