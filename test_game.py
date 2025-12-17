#!/usr/bin/env python3
"""
宝石消消乐游戏测试脚本
用于验证游戏的核心功能是否正常工作
"""

import sys
import os

# 将项目根目录添加到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame
from config import *
from game import Game
from gem import Gem


def test_gem_creation():
    """测试宝石类的创建和基本属性"""
    print("=== 测试宝石类 ===")

    # 创建一个宝石实例
    gem = Gem(row=0, col=0, gem_type=2)

    # 验证宝石属性
    assert gem.row == 0, f"预期行号为 0，实际为 {gem.row}"
    assert gem.col == 0, f"预期列号为 0，实际为 {gem.col}"
    assert gem.gem_type == 2, f"预期宝石类型为 2，实际为 {gem.gem_type}"
    assert gem.special_type is None, f"预期特殊类型为 None，实际为 {gem.special_type}"
    assert not gem.is_being_removed, f"预期 is_being_removed 为 False，实际为 {gem.is_being_removed}"

    print("OK 宝石类属性测试通过")


def test_game_initialization():
    """测试游戏类的初始化"""
    print("\n=== 测试游戏初始化 ===")

    # 初始化 Pygame（仅用于测试）
    pygame.init()

    # 创建游戏实例
    game = Game()

    # 验证游戏属性
    assert game.grid is not None, "网格未初始化"
    assert len(game.grid) == GRID_SIZE, f"预期网格大小为 {GRID_SIZE}，实际为 {len(game.grid)}"
    assert len(game.grid[0]) == GRID_SIZE, f"预期网格行长度为 {GRID_SIZE}，实际为 {len(game.grid[0])}"
    assert game.score == INITIAL_SCORE, f"预期初始分数为 {INITIAL_SCORE}，实际为 {game.score}"
    assert game.level == 0, f"预期初始关卡为 0，实际为 {game.level}"
    assert game.moves == MOVE_LIMITS[0], f"预期初始移动步数为 {MOVE_LIMITS[0]}，实际为 {game.moves}"

    print("OK 游戏初始化测试通过")


def test_match_detection():
    """测试匹配检测功能"""
    print("\n=== 测试匹配检测 ===")

    # 创建游戏实例
    game = Game()

    # 清空网格，手动创建匹配
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            game.grid[row][col] = Gem(row, col, gem_type=0)

    # 创建横向匹配
    for col in range(3):
        game.grid[0][col] = Gem(0, col, gem_type=1)

    # 创建纵向匹配
    for row in range(3):
        game.grid[row][3] = Gem(row, 3, gem_type=2)

    # 检测匹配
    matches = game.find_matches()

    # 验证结果
    assert len(matches) >= 2, f"预期至少有 2 个匹配，实际有 {len(matches)} 个"

    print("OK 匹配检测测试通过")


def test_gem_swapping():
    """测试宝石交换功能"""
    print("\n=== 测试宝石交换 ===")

    # 创建游戏实例
    game = Game()

    # 清空网格，手动创建可交换的匹配场景
    # 创建一个横向 3 连的场景，只需要交换相邻的宝石即可
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            game.grid[row][col] = Gem(row, col, gem_type=0)

    # 设置可交换的场景：第 0 行第 0-2 列需要 3 个相同宝石
    for col in range(2):
        game.grid[0][col] = Gem(0, col, gem_type=1)

    # 在第 0 行第 3 列设置另一个相同宝石
    game.grid[0][3] = Gem(0, 3, gem_type=1)

    # 获取两个相邻的宝石，交换后应该形成 3 连 (0,1), (0,2), (0,3)
    gem1 = game.grid[0][1]  # 宝石类型为 1
    gem2 = game.grid[0][2]  # 宝石类型为 0

    # 保存交换前的宝石类型
    type1 = gem1.gem_type  # 应该是 1
    type2 = gem2.gem_type  # 应该是 0

    # 执行交换
    game.swap_gems(gem1, gem2)

    # 更新游戏状态以完成交换
    while game.is_swapping:
        game.update()

    # 验证宝石是否交换 - 由于这是一个有效的交换，应该会成功
    assert game.grid[0][1].gem_type == type2, "宝石交换失败"
    assert game.grid[0][2].gem_type == type1, "宝石交换失败"

    print("OK 宝石交换测试通过")


def run_all_tests():
    """运行所有测试"""
    print("=" * 50)
    print("开始宝石消消乐游戏功能测试")
    print("=" * 50)

    try:
        test_gem_creation()
        test_game_initialization()
        test_match_detection()
        test_gem_swapping()

        print("\n" + "=" * 50)
        print("所有测试通过！游戏核心功能正常工作")
        print("=" * 50)

    except Exception as e:
        print(f"\n测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()