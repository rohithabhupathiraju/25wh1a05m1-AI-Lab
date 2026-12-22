from collections import deque

def bfs(maze, start, goal):
    rows = len(maze)
    cols = len(maze[0])

    queue = deque([(start, [start])])
    visited = {start}

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    while queue:
        current, path = queue.popleft()

        if current == goal:
            return path

        r, c = current

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and
                0 <= nc < cols and
                maze[nr][nc] == 0 and
                (nr, nc) not in visited):

                visited.add((nr, nc))

                queue.append(
                    ((nr, nc), path + [(nr, nc)])
                )

    return None


maze = [
    [0,0,1,0,0],
    [0,0,1,0,1],
    [1,0,0,0,0],
    [1,1,1,0,1],
    [0,0,0,0,0]
]

start = (0,0)
goal = (4,4)

path = bfs(maze, start, goal)

if path:
    print("Shortest Path:", path)
    print("Shortest Distance:", len(path)-1)
else:
    print("No path found")