"""
宝石类定义
"""

import pygame
import random
from config import *


class Gem:
    """宝石类"""

    def __init__(self, row: int, col: int, gem_type: int = None):
        """
        初始化宝石
        :param row: 行索引
        :param col: 列索引
        :param gem_type: 宝石类型（0-5，对应不同颜色）
        """
        self.row = row
        self.col = col
        self.gem_type = gem_type if gem_type is not None else random.randint(0, len(GEM_COLORS)-1)
        self.special_type = None  # 特殊宝石类型，None表示普通宝石
        self.target_row = row  # 目标行（用于动画）
        self.target_col = col  # 目标列（用于动画）
        self.is_being_removed = False  # 是否正在被消除
        self.flash_frame = 0  # 闪烁动画帧数

    def get_position(self) -> tuple[int, int]:
        """
        获取宝石在屏幕上的位置
        :return: (x, y) 坐标
        """
        # 计算网格的起始位置，使其居中显示
        start_x = (WINDOW_WIDTH - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2
        start_y = (GRID_HEIGHT - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2

        x = start_x + self.col * (GEM_SIZE + GEM_GAP)
        y = start_y + self.row * (GEM_SIZE + GEM_GAP)

        return x, y

    def get_target_position(self) -> tuple[int, int]:
        """
        获取宝石目标位置的坐标
        :return: (x, y) 目标坐标
        """
        start_x = (WINDOW_WIDTH - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2
        start_y = (GRID_HEIGHT - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2

        x = start_x + self.target_col * (GEM_SIZE + GEM_GAP)
        y = start_y + self.target_row * (GEM_SIZE + GEM_GAP)

        return x, y

    def update(self):
        """更新宝石状态（用于动画）"""
        # 移动到目标位置
        if abs(self.row - self.target_row) > 0.1:
            direction = 1 if self.target_row > self.row else -1
            self.row += direction * DROP_SPEED
            # 防止过度移动
            if direction > 0 and self.row > self.target_row:
                self.row = self.target_row
            elif direction < 0 and self.row < self.target_row:
                self.row = self.target_row

        if abs(self.col - self.target_col) > 0.1:
            direction = 1 if self.target_col > self.col else -1
            self.col += direction * SWAP_SPEED
            # 防止过度移动
            if direction > 0 and self.col > self.target_col:
                self.col = self.target_col
            elif direction < 0 and self.col < self.target_col:
                self.col = self.target_col

        # 更新闪烁动画
        if self.is_being_removed:
            self.flash_frame += 1

    def draw(self, surface: pygame.Surface):
        """
        在指定表面上绘制宝石
        :param surface: 绘制表面
        """
        x, y = self.get_position()

        # 绘制宝石主体
        color = GEM_COLORS[self.gem_type]

        # 根据闪烁状态调整颜色
        if self.is_being_removed:
            # 闪烁效果：交替显示正常颜色和白色
            if self.flash_frame % 4 < 2:
                color = (255, 255, 255)

        # 绘制圆角矩形宝石
        pygame.draw.rect(surface, color, (x, y, GEM_SIZE, GEM_SIZE), border_radius=GEM_RADIUS)

        # 绘制宝石高光（增加立体感）
        highlight_color = (255, 255, 255, 100)
        highlight_surface = pygame.Surface((GEM_SIZE, GEM_SIZE), pygame.SRCALPHA)
        pygame.draw.rect(highlight_surface, highlight_color, (x - x, y - y, GEM_SIZE, GEM_SIZE // 2),
                         border_radius=GEM_RADIUS)
        surface.blit(highlight_surface, (x, y))

        # 绘制特殊宝石标记
        if self.special_type == SPECIAL_GEM_ROCKET:
            # 绘制火箭标记（简单的三角形）
            rocket_color = (255, 255, 255)
            center_x = x + GEM_SIZE // 2
            center_y = y + GEM_SIZE // 2
            pygame.draw.polygon(surface, rocket_color, [
                (center_x, center_y - 10),
                (center_x - 5, center_y + 10),
                (center_x + 5, center_y + 10)
            ])
        elif self.special_type == SPECIAL_GEM_BOMB:
            # 绘制炸弹标记（简单的圆形）
            bomb_color = (255, 0, 0)
            center_x = x + GEM_SIZE // 2
            center_y = y + GEM_SIZE // 2
            pygame.draw.circle(surface, bomb_color, (center_x, center_y), 8)

    def set_position(self, row: int, col: int, animate: bool = False):
        """
        设置宝石位置
        :param row: 新行索引
        :param col: 新列索引
        :param animate: 是否使用动画
        """
        if animate:
            self.target_row = row
            self.target_col = col
        else:
            self.row = row
            self.col = col
            self.target_row = row
            self.target_col = col

    def mark_for_removal(self):
        """标记宝石为待消除"""
        self.is_being_removed = True
        self.flash_frame = 0