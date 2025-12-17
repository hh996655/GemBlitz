#!/usr/bin/env python3
"""
调试脚本，用于测试宝石交换和匹配检测功能
"""

import sys
import os

# 将项目根目录添加到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game import Game
from gem import Gem
import pygame

print("宝石交换调试工具")
print("=" * 50)

# 初始化 Pygame
pygame.init()

try:
    # 创建游戏对象
    game = Game()

    # 清空网格，创建一个可交换的测试场景
    print("\n设置测试场景...")
    for row in range(8):
        for col in range(8):
            # 创建一个测试场景：第 0 行有 [0, 1, 0, 0, 2, 2, 2, 3]
            if row == 0:
                if col == 0:
                    game.grid[row][col] = Gem(row, col, 0)  # 红色
                elif col == 1:
                    game.grid[row][col] = Gem(row, col, 1)  # 绿色
                elif col == 2:
                    game.grid[row][col] = Gem(row, col, 0)  # 红色
                elif col == 3:
                    game.grid[row][col] = Gem(row, col, 0)  # 红色
                elif col == 4:
                    game.grid[row][col] = Gem(row, col, 2)  # 蓝色
                elif col == 5:
                    game.grid[row][col] = Gem(row, col, 2)  # 蓝色
                elif col == 6:
                    game.grid[row][col] = Gem(row, col, 2)  # 蓝色
                else:
                    game.grid[row][col] = Gem(row, col, 3)  # 黄色
            else:
                game.grid[row][col] = Gem(row, col, 4)  # 橙色

    print("测试场景设置完成！")
    print("第 0 行宝石类型: ", end="")
    for col in range(8):
        print(game.grid[0][col].gem_type, end=" ")
    print()
    print("可以看到第 0 行有 [0, 1, 0, 0]，如果我们交换位置 (0,1) 和 (0,2)，应该形成 3 个 0 连在一起")

    # 测试交换宝石
    print("\n开始交换宝石 (0,1) 和 (0,2)...")
    gem1 = game.grid[0][1]
    gem2 = game.grid[0][2]

    print(f"宝石 1: 位置 ({gem1.row}, {gem1.col}), 类型 {gem1.gem_type}")
    print(f"宝石 2: 位置 ({gem2.row}, {gem2.col}), 类型 {gem2.gem_type}")

    # 保存原始状态
    original_gem1_type = gem1.gem_type
    original_gem2_type = gem2.gem_type
    original_grid_0_1 = game.grid[0][1]
    original_grid_0_2 = game.grid[0][2]

    # 执行交换
    game.swap_gems(gem1, gem2)

    print("\n交换后的状态:")
    print(f"网格位置 (0,1): 类型 {game.grid[0][1].gem_type}")
    print(f"网格位置 (0,2): 类型 {game.grid[0][2].gem_type}")

    # 检查交换是否成功
    if game.grid[0][1].gem_type == original_gem2_type and game.grid[0][2].gem_type == original_gem1_type:
        print("✓ 宝石在网格中交换成功")
    else:
        print("✗ 宝石在网格中交换失败")

    # 检查匹配
    print("\n检查匹配...")
    matches = game.find_matches()
    print(f"找到 {len(matches)} 个匹配")

    if matches:
        print("匹配详情:")
        for i, match in enumerate(matches):
            print(f"  匹配 {i+1}: {len(match)} 个宝石")
            for gem in match:
                print(f"    - 位置 ({gem.row}, {gem.col}), 类型 {gem.gem_type}")
    else:
        print("没有找到匹配，这说明有问题！")
        print("我们期望交换后能看到 3 个 0 类型的宝石连在一起")

    print("\n手动检查第 0 行现在的状态:")
    print("第 0 行宝石类型: ", end="")
    for col in range(8):
        print(game.grid[0][col].gem_type, end=" ")
    print()

    # 检查是否有 3 个连续的 0
    count = 0
    max_count = 0
    for col in range(8):
        if game.grid[0][col].gem_type == 0:
            count += 1
            max_count = max(max_count, count)
        else:
            count = 0

    print(f"\n第 0 行中连续 0 的最大数量: {max_count}")
    if max_count >= 3:
        print("✓ 应该能检测到匹配")
    else:
        print("✗ 没有足够的连续宝石")

except Exception as e:
    print(f"\n调试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

finally:
    pygame.quit()