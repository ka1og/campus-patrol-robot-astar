import heapq

import matplotlib.pyplot as plt

from matplotlib.colors import ListedColormap

grid = [
    [0, 0, 1, 1, 1, 1, 0, 2, 2, 0, 1, 1, 1, 1, 1],
    [2, 0, 0, 0, 0, 1, 0, 2, 2, 0, 1, 1, 1, 1, 1],
    [2, 0, 1, 1, 1, 1, 0, 2, 2, 0, 0, 0, 0, 0, 0],
    [2, 0, 0, 0, 0, 1, 0, 2, 2, 0, 2, 2, 2, 2, 0],
    [2, 0, 1, 1, 1, 1, 0, 2, 2, 0, 2, 2, 2, 2, 0],

    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [1, 1, 0, 0, 2, 2, 1, 1, 1, 0, 0, 2, 2, 2, 0],
    [1, 1, 0, 0, 2, 2, 1, 1, 1, 0, 0, 2, 2, 2, 0],
    [1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 2, 2, 2, 0],

    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0],
    [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0],
    [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0],
    [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0],

    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [1, 1, 0, 0, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 0],
    [1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 0],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (18, 8)


start = (0, 0)     # Excel A1
goal = (18, 8)     # Excel I19


def get_neighbors(position):
    row, col = position

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
            if grid[new_row][new_col] == 0:
                neighbors.append((new_row, new_col))

    return neighbors


def heuristic(position, goal):
    row1, col1 = position
    row2, col2 = goal

    return abs(row1 - row2) + abs(col1 - col2)


def astar(start, goal):
    open_list = []

    heapq.heappush(
        open_list,
        (heuristic(start, goal), 0, start)
    )

    g_score = {
        start: 0
    }

    came_from = {}

    while open_list:
        current_f, current_g, current = heapq.heappop(open_list)

        if current == goal:
            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()

            return path

        for neighbor in get_neighbors(current):
            new_g = current_g + 1

            if neighbor not in g_score or new_g < g_score[neighbor]:
                g_score[neighbor] = new_g

                came_from[neighbor] = current

                h = heuristic(neighbor, goal)
                f = new_g + h

                heapq.heappush(
                    open_list,
                    (f, new_g, neighbor)
                )

    return None


path = astar(start, goal)

def show_map(grid, start, goal, path):
    campus_cmap = ListedColormap([
        "white",  # 0：道路
        "gray",  # 1：建筑物
        "lightgreen"  # 2：草坪
    ])

    plt.imshow(
        grid,
        cmap=campus_cmap,
        origin="upper",
        vmin=0,
        vmax=2
    )

    # 画起点
    plt.scatter(
        start[1],
        start[0],
        marker="o",
        s=150,
        label="Start"
    )

    # 画终点
    plt.scatter(
        goal[1],
        goal[0],
        marker="*",
        s=220,
        label="Goal"
    )

    # 画路径
    if path:
        path_rows = []
        path_cols = []

        for row, col in path:
            path_rows.append(row)
            path_cols.append(col)

        plt.plot(
            path_cols,
            path_rows,
            linewidth=3,
            label="Path"
        )

    plt.xticks(range(len(grid[0])))
    plt.yticks(range(len(grid)))

    plt.grid(True)
    plt.legend()

    plt.title("A* Path Planning")
    plt.xlabel("Column")
    plt.ylabel("Row")

    plt.show()

print("找到的路径：")
print(path)
show_map(grid, start, goal, path)