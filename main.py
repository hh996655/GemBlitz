"""
宝石消消乐游戏主程序
"""

import pygame
from config import *
from game import Game


def main():
    """游戏主函数"""
    # 初始化 Pygame
    pygame.init()

    # 创建游戏窗口
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("宝石消消乐")

    # 创建游戏对象
    game = Game()

    # 设置游戏时钟
    clock = pygame.time.Clock()

    # 游戏主循环
    running = True
    while running:
        # 控制帧率
        delta_time = clock.tick(FPS)

        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键点击
                    mouse_pos = pygame.mouse.get_pos()
                    game.handle_mouse_click(mouse_pos)

        # 更新游戏状态
        game.update()

        # 绘制游戏界面
        game.draw(screen)

        # 刷新屏幕
        pygame.display.flip()

    # 退出游戏
    pygame.quit()


if __name__ == "__main__":
    main()