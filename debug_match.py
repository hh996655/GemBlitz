#!/usr/bin/env python3
"""
调试匹配检测功能
"""

import sys
import os

# 将项目根目录添加到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game import Game
from gem import Gem
import pygame

print("匹配检测调试工具")
print("=" * 50)

# 初始化 Pygame
pygame.init()

try:
    # 创建游戏对象
    game = Game()

    print("\n创建一个简单的测试场景：")
    print("第 0 行：[0, 0, 0, 1, 1, 1, 2, 2]")

    # 设置简单的测试场景
    for row in range(8):
        for col in range(8):
            if row == 0:
                if col in [0, 1, 2]:
                    game.grid[row][col] = Gem(row, col, 0)
                elif col in [3, 4, 5]:
                    game.grid[row][col] = Gem(row, col, 1)
                else:
                    game.grid[row][col] = Gem(row, col, 2)
            else:
                game.grid[row][col] = Gem(row, col, 3)

    # 打印当前网格状态
    print("\n当前第 0 行状态:")
    for col in range(8):
        print(f"[{game.grid[0][col].gem_type}]", end="")
    print()

    # 检查匹配
    print("\n调用 find_matches()...")
    matches = game.find_matches()

    print(f"\n找到 {len(matches)} 个匹配:")
    for i, match_list in enumerate(matches):
        print(f"  匹配 {i+1}: {len(match_list)} 个宝石")
        for j, gem in enumerate(match_list):
            print(f"    宝石 {j+1}: 位置({gem.row}, {gem.col}), 类型{gem.gem_type}")

    if len(matches) >= 2:
        print("\n测试成功！检测到了 2 个匹配。")
    else:
        print("\n测试失败！没有检测到预期的匹配。")

except Exception as e:
    print(f"\n调试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

finally:
    pygame.quit()