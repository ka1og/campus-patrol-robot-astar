# 1. 二维网格地图
# 0 = 可以通行
# 1 = 障碍物
import heapq

grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0]
]


# 2. 起点和终点
start = (0, 0)
goal = (4, 4)


# 3. 定义一个函数：寻找当前位置的合法邻居
def get_neighbors(position):
    row, col = position



    # 上、下、左、右
    directions = [
        (-1, 0),  # 上
        (1, 0),   # 下
        (0, -1),  # 左
        (0, 1)    # 右
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        # 判断新位置有没有超出地图
        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):

            # 判断新位置是不是障碍物
            if grid[new_row][new_col] == 0:
                neighbors.append((new_row, new_col))

    return neighbors

def heuristic(position, goal):
    row1, col1 = position
    row2, col2 = goal

    distance = abs(row1 - row2) + abs(col1 - col2)

    return distance

# 4. 测试
print("起点：", start)
print("终点：", goal)
print("起点可以走到：", get_neighbors(start))

print("起点到终点的估计距离 h：", heuristic(start, goal))
print("(2, 2) 到终点的估计距离 h：", heuristic((2, 2), goal))
print("\n--- 计算起点邻居的 g、h、f ---")

neighbors = get_neighbors(start)

for neighbor in neighbors:
    g = 1
    h = heuristic(neighbor, goal)
    f = g + h

    print("节点：", neighbor)
    print("g =", g)
    print("h =", h)
    print("f =", f)
    print()

print("\n--- 测试 Open List ---")

open_list = []

heapq.heappush(open_list, (8, (1, 0)))
heapq.heappush(open_list, (6, (2, 1)))
heapq.heappush(open_list, (9, (0, 2)))
heapq.heappush(open_list, (5, (3, 2)))

print("Open List：", open_list)

current = heapq.heappop(open_list)

print("取出的节点：", current)