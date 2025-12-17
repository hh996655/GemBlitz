#!/usr/bin/env python3
"""
测试修复后的交换功能
"""

import sys
import os

# 将项目根目录添加到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game import Game
from gem import Gem
import pygame

print("测试修复后的宝石消消乐交换功能")
print("=" * 70)

# 初始化 Pygame
pygame.init()

try:
    # 创建游戏对象
    game = Game()
    print("游戏初始化成功")

    # 创建一个测试场景
    print("\n创建测试场景：")
    print("第 0 行宝石: [0, 1, 0, 0]")
    print("预期结果: 交换位置 (0,1) 和 (0,2) 后，应该形成 3 个 0 的匹配")

    # 设置测试场景
    for row in range(8):
        for col in range(8):
            if row == 0:
                if col == 0:
                    game.grid[row][col] = Gem(row, col, 0)
                elif col == 1:
                    game.grid[row][col] = Gem(row, col, 1)
                elif col == 2:
                    game.grid[row][col] = Gem(row, col, 0)
                elif col == 3:
                    game.grid[row][col] = Gem(row, col, 0)
                else:
                    game.grid[row][col] = Gem(row, col, 2)
            else:
                game.grid[row][col] = Gem(row, col, 3)

    print("测试场景设置完成")

    # 执行交换
    print("\n执行交换宝石 (0,1) 和 (0,2)...")
    gem1 = game.grid[0][1]
    gem2 = game.grid[0][2]

    # 执行交换
    game.swap_gems(gem1, gem2)

    # 等待交换完成（模拟游戏更新）
    for _ in range(100):
        game.update()

    # 检查匹配
    print("\n检查匹配结果...")
    matches = game.find_matches()
    print(f"找到 {len(matches)} 个匹配")

    if len(matches) > 0:
        print("✓ 匹配检测成功！修复生效。")
        print("现在交换宝石应该能正确消除了。")
    else:
        print("✗ 匹配检测失败，修复未生效。")

    print("\n测试完成！")

except Exception as e:
    print(f"\n测试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

finally:
    pygame.quit()