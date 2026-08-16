import contextlib
import csv
import importlib
import io
import os
from pathlib import Path
import sys
import unittest
import warnings

# 测试时使用非交互绘图后端，避免弹出窗口。
os.environ["MPLBACKEND"] = "Agg"

import matplotlib.pyplot as plt

import main_v3_statistics as planning


class ThreeMapExperimentTests(unittest.TestCase):
    def setUp(self):
        plt.close("all")

    def tearDown(self):
        plt.close("all")

    def test_main_py_exposes_final_entry_point(self):
        # main.py 应只作为最终版程序入口，不在导入时自动运行实验。
        sys.modules.pop("main", None)
        with contextlib.redirect_stdout(io.StringIO()):
            main_module = importlib.import_module("main")

        self.assertIs(main_module.main, planning.main)

    def test_all_maps_are_20_by_15_and_endpoints_are_roads(self):
        for grid in (
            planning.simple_grid,
            planning.medium_grid,
            planning.complex_grid,
        ):
            self.assertEqual(20, len(grid))
            self.assertTrue(all(len(row) == 15 for row in grid))
            self.assertEqual(0, grid[planning.start[0]][planning.start[1]])
            self.assertEqual(0, grid[planning.goal[0]][planning.goal[1]])

    def test_same_astar_solves_all_maps_with_increasing_difficulty(self):
        results = []

        for grid in (
            planning.simple_grid,
            planning.medium_grid,
            planning.complex_grid,
        ):
            path, searched_nodes, running_time = planning.astar(
                grid,
                planning.start,
                planning.goal,
            )
            self.assertIsNotNone(path)
            self.assertGreater(searched_nodes, 0)
            self.assertGreaterEqual(running_time, 0)
            results.append((len(path) - 1, searched_nodes))

        self.assertEqual([26, 28, 56], [result[0] for result in results])
        self.assertLess(results[0][1], results[1][1])
        self.assertLess(results[1][1], results[2][1])

    def test_main_runs_three_experiments_and_creates_three_figures(self):
        output = io.StringIO()

        # 包装真实 A*，既保留真实搜索，又统计三张地图的总运行次数。
        original_astar = planning.astar
        astar_call_count = 0

        def counting_astar(grid, start, goal):
            nonlocal astar_call_count
            astar_call_count += 1
            return original_astar(grid, start, goal)

        planning.astar = counting_astar
        try:
            with contextlib.redirect_stdout(output), warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                planning.main()
        finally:
            planning.astar = original_astar

        printed_text = output.getvalue()
        for map_name in ("Simple", "Medium", "Complex"):
            self.assertIn(f"地图：{map_name}", printed_text)

        self.assertEqual(3000, astar_call_count)
        self.assertEqual(3, printed_text.count("规划状态：成功"))
        self.assertEqual(3, printed_text.count("路径长度："))
        self.assertEqual(3, printed_text.count("搜索节点数："))
        self.assertEqual(3, printed_text.count("平均运行时间："))
        self.assertEqual(3, printed_text.count(" ms"))
        self.assertEqual(3, len(plt.get_fignums()))

        results_folder = Path(planning.__file__).parent / "results"
        for image_name in (
            "simple_path.png",
            "medium_path.png",
            "complex_path.png",
        ):
            image_path = results_folder / image_name
            self.assertTrue(image_path.is_file())
            self.assertGreater(image_path.stat().st_size, 0)

        csv_path = results_folder / "experiment_results.csv"
        with csv_path.open("r", newline="", encoding="utf-8-sig") as csv_file:
            csv_reader = csv.DictReader(csv_file)
            rows = list(csv_reader)

        self.assertEqual(
            [
                "Map",
                "Success",
                "Path Length",
                "Searched Nodes",
                "Average Runtime (ms)",
            ],
            csv_reader.fieldnames,
        )
        self.assertEqual(["Simple", "Medium", "Complex"], [row["Map"] for row in rows])
        self.assertEqual(["True", "True", "True"], [row["Success"] for row in rows])
        self.assertEqual(["26", "28", "56"], [row["Path Length"] for row in rows])
        self.assertEqual(["75", "93", "113"], [row["Searched Nodes"] for row in rows])
        self.assertTrue(all(float(row["Average Runtime (ms)"]) > 0 for row in rows))


if __name__ == "__main__":
    unittest.main()
