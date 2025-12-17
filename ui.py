"""
用户界面类定义
"""

import pygame
from config import *


class UI:
    """用户界面类"""

    def __init__(self):
        """初始化UI"""
        # 加载字体
        pygame.font.init()

        # 尝试加载系统中文字体
        self.font = self.load_chinese_font(36)
        self.large_font = self.load_chinese_font(72)
        self.small_font = self.load_chinese_font(24)

    def load_chinese_font(self, size):
        """尝试加载中文字体，如果失败则使用默认字体"""
        # 常见中文字体名称列表
        chinese_fonts = [
            "Microsoft YaHei",
            "SimHei",
            "KaiTi",
            "SimSun",
            "FangSong",
            "PingFang SC",
            "Hiragino Sans GB",
            "Heiti SC",
            "STSong",
            "STHeiti"
        ]

        for font_name in chinese_fonts:
            try:
                return pygame.font.SysFont(font_name, size)
            except:
                continue

        # 如果没有找到任何中文字体，使用默认字体
        return pygame.font.Font(None, size)

    def draw(self, surface: pygame.Surface, score: int, target_score: int, moves: int, combo: int):
        """
        绘制UI
        :param surface: 绘制表面
        :param score: 当前分数
        :param target_score: 目标分数
        :param moves: 剩余移动步数
        :param combo: 当前连锁数
        """
        # 绘制底部UI背景
        pygame.draw.rect(surface, (40, 40, 60), (0, GRID_HEIGHT, WINDOW_WIDTH, 100))

        # 绘制分数信息
        score_text = self.font.render(f"分数: {score}/{target_score}", True, (255, 255, 255))
        surface.blit(score_text, (20, GRID_HEIGHT + 20))

        # 绘制剩余步数
        moves_text = self.font.render(f"剩余步数: {moves}", True, (255, 255, 255))
        surface.blit(moves_text, (350, GRID_HEIGHT + 20))

        # 绘制连锁信息（如果有）
        if combo > 1:
            combo_text = self.large_font.render(f"Combo ×{combo}", True, (255, 215, 0))
            text_rect = combo_text.get_rect(center=(WINDOW_WIDTH // 2, GRID_HEIGHT // 2))
            surface.blit(combo_text, text_rect)

    def draw_game_over(self, surface: pygame.Surface, score: int, is_win: bool):
        """
        绘制游戏结束界面
        :param surface: 绘制表面
        :param score: 最终分数
        :param is_win: 是否胜利
        """
        # 绘制半透明背景
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        surface.blit(overlay, (0, 0))

        # 绘制游戏结束文本
        if is_win:
            title_text = self.large_font.render("恭喜胜利！", True, (255, 215, 0))
        else:
            title_text = self.large_font.render("游戏结束", True, (255, 0, 0))

        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
        surface.blit(title_text, title_rect)

        # 绘制最终分数
        score_text = self.font.render(f"最终分数: {score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
        surface.blit(score_text, score_rect)

        # 绘制重新开始按钮
        restart_text = self.font.render("重新开始", True, (255, 255, 255))
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40))

        # 绘制按钮背景
        pygame.draw.rect(surface, (60, 179, 113),
                         (restart_rect.left - 20, restart_rect.top - 10,
                          restart_rect.width + 40, restart_rect.height + 20),
                         border_radius=8)
        surface.blit(restart_text, restart_rect)

    def draw_level_complete(self, surface: pygame.Surface, score: int, next_level: int):
        """
        绘制关卡完成界面
        :param surface: 绘制表面
        :param score: 当前分数
        :param next_level: 下一关编号
        """
        # 绘制半透明背景
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        surface.blit(overlay, (0, 0))

        # 绘制关卡完成文本
        title_text = self.large_font.render("关卡完成！", True, (255, 215, 0))
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
        surface.blit(title_text, title_rect)

        # 绘制当前分数
        score_text = self.font.render(f"当前分数: {score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30))
        surface.blit(score_text, score_rect)

        # 绘制下一关信息
        next_level_text = self.font.render(f"即将进入第 {next_level} 关", True, (255, 255, 255))
        next_level_rect = next_level_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10))
        surface.blit(next_level_text, next_level_rect)

        # 绘制继续按钮
        continue_text = self.font.render("继续", True, (255, 255, 255))
        continue_rect = continue_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 70))

        # 绘制按钮背景
        pygame.draw.rect(surface, (60, 179, 113),
                         (continue_rect.left - 20, continue_rect.top - 10,
                          continue_rect.width + 40, continue_rect.height + 20),
                         border_radius=8)
        surface.blit(continue_text, continue_rect)

    def is_restart_button_clicked(self, mouse_pos: tuple[int, int]) -> bool:
        """
        检查是否点击了重新开始按钮
        :param mouse_pos: 鼠标位置
        :return: 是否点击按钮
        """
        restart_text = self.font.render("重新开始", True, (255, 255, 255))
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40))

        button_rect = pygame.Rect(restart_rect.left - 20, restart_rect.top - 10,
                                   restart_rect.width + 40, restart_rect.height + 20)

        return button_rect.collidepoint(mouse_pos)

    def is_continue_button_clicked(self, mouse_pos: tuple[int, int]) -> bool:
        """
        检查是否点击了继续按钮
        :param mouse_pos: 鼠标位置
        :return: 是否点击按钮
        """
        continue_text = self.font.render("继续", True, (255, 255, 255))
        continue_rect = continue_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 70))

        button_rect = pygame.Rect(continue_rect.left - 20, continue_rect.top - 10,
                                   continue_rect.width + 40, continue_rect.height + 20)

        return button_rect.collidepoint(mouse_pos)