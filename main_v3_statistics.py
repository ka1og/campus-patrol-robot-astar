import csv
import heapq
from pathlib import Path
import time

import matplotlib.pyplot as plt

from matplotlib.colors import ListedColormap

# Simple：道路结构简单，存在一条清晰的纵向道路和底部横向道路。
simple_grid = [
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 2],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# Medium：保留原来的园区地图。
medium_grid = [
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

# Complex：三道交错开口的障碍带使机器人需要多次绕行。
complex_grid = [
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 0, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 0, 0, 0, 1, 1, 2, 2],
    [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0, 1, 1, 2, 2]
]


start = (0, 0)     # Excel A1
goal = (18, 8)     # Excel I19


def get_neighbors(position, grid):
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


def astar(grid, start, goal):

    # 记录 A* 开始运行的时间
    start_time = time.perf_counter()

    open_list = []

    heapq.heappush(
        open_list,
        (heuristic(start, goal), 0, start)
    )

    g_score = {
        start: 0
    }

    came_from = {}

    # 已经搜索过的节点
    closed_set = set()

    while open_list:

        current_f, current_g, current = heapq.heappop(open_list)

        # 如果这个节点已经处理过，就跳过
        if current in closed_set:
            continue

        # 标记为已经搜索
        closed_set.add(current)

        # 找到终点
        if current == goal:

            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()

            # 记录结束时间
            end_time = time.perf_counter()

            running_time = end_time - start_time

            return path, len(closed_set), running_time

        # 搜索当前节点的邻居
        for neighbor in get_neighbors(current, grid):

            if neighbor in closed_set:
                continue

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

    # Open List 已经为空，但仍然没有找到终点
    end_time = time.perf_counter()

    running_time = end_time - start_time

    return None, len(closed_set), running_time


def show_map(grid, start, goal, path, map_name, image_path):
    # 每张地图建立一张独立的结果图。
    plt.figure(figsize=(10, 7))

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

    plt.title(f"A* Path Planning - {map_name}")
    plt.xlabel("Column")
    plt.ylabel("Row")

    # 保存当前地图的路径规划图，之后仍可正常显示。
    plt.savefig(image_path, dpi=300, bbox_inches="tight")


def run_experiment(map_name, grid, start, goal, image_path):
    """运行一张地图并统一输出实验指标。"""
    repeat_count = 1000
    total_running_time = 0.0

    # 重复搜索并累加纯 A* 搜索时间，绘图不在计时范围内。
    for _ in range(repeat_count):
        path, searched_nodes, running_time = astar(grid, start, goal)
        total_running_time += running_time

    average_running_time_ms = (
        total_running_time / repeat_count * 1000
    )

    print(f"\n地图：{map_name}")

    success = path is not None
    path_length = len(path) - 1 if path else ""

    if success:
        print("规划状态：成功")
        print("路径长度：", path_length)
    else:
        print("规划状态：失败")
        print("路径长度：无")

    print("搜索节点数：", searched_nodes)
    print(f"平均运行时间：{average_running_time_ms:.6f} ms")

    show_map(grid, start, goal, path, map_name, image_path)

    # 返回一行结果，供主函数统一写入 CSV。
    return {
        "Map": map_name,
        "Success": success,
        "Path Length": path_length,
        "Searched Nodes": searched_nodes,
        "Average Runtime (ms)": f"{average_running_time_ms:.6f}"
    }


def main():
    # 结果文件统一保存在主程序旁边的 results 文件夹中。
    results_folder = Path(__file__).parent / "results"
    results_folder.mkdir(exist_ok=True)

    # 用同一个循环和同一个 A* 函数依次完成三组实验。
    experiments = [
        ("Simple", simple_grid),
        ("Medium", medium_grid),
        ("Complex", complex_grid)
    ]

    experiment_results = []

    for map_name, grid in experiments:
        image_path = results_folder / f"{map_name.lower()}_path.png"
        result = run_experiment(
            map_name,
            grid,
            start,
            goal,
            image_path
        )
        experiment_results.append(result)

    # 将三组指标写入同一个 CSV 文件。
    csv_path = results_folder / "experiment_results.csv"
    field_names = [
        "Map",
        "Success",
        "Path Length",
        "Searched Nodes",
        "Average Runtime (ms)"
    ]

    with csv_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(experiment_results)

    # 三组计算完成后统一显示三张结果图。
    plt.show()


if __name__ == "__main__":
    main()
