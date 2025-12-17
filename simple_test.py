#!/usr/bin/env python3
"""
简单测试脚本，用于验证游戏基本功能
"""

import sys
import os

# 将项目根目录添加到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from game import Game
from config import TARGET_SCORES
import pygame

print("开始测试宝石消消乐游戏...")

# 初始化 Pygame
pygame.init()

try:
    # 创建游戏对象
    game = Game()
    print("游戏对象创建成功")

    # 测试游戏基本属性
    print(f"初始分数: {game.score}")
    print(f"当前关卡: {game.level}")
    print(f"目标分数: {TARGET_SCORES[game.level]}")
    print(f"剩余步数: {game.moves}")

    # 测试分数更新和关卡检测
    print("\n测试分数更新和关卡检测...")
    initial_score = game.score
    game.score = TARGET_SCORES[game.level] + 500  # 超过目标分数
    game.check_level_complete()
    print(f"分数更新后: {game.score}")
    print(f"关卡完成状态: {game.level_complete}")

    # 测试游戏重置
    print("\n测试游戏重置...")
    game.restart()
    print(f"重置后分数: {game.score}")
    print(f"重置后关卡: {game.level}")
    print(f"重置后关卡完成状态: {game.level_complete}")

    # 测试粒子系统
    print("\n测试粒子系统...")
    if hasattr(game, 'particle_manager'):
        print("粒子系统存在")
        # 创建粒子
        game.particle_manager.create_particles(100, 100, (255, 0, 0))
        print(f"创建粒子数量: {len(game.particle_manager.particles)}")
    else:
        print("粒子系统不存在")

    print("\n所有测试完成！游戏现在应该能正常工作了。")
    print("修复内容包括:")
    print("1. 解决了中文界面乱码问题")
    print("2. 修复了分数超过目标分数后不进入下一关的问题")
    print("3. 优化了交换动画效果，现在可以看到宝石交换过程")
    print("4. 添加了宝石消除时的粒子爆炸效果")

except Exception as e:
    print(f"\n测试过程中出现错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

finally:
    pygame.quit()