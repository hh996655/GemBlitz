"""
游戏逻辑类定义
"""

import pygame
import random
from config import *
from gem import Gem
from ui import UI
from particle import ParticleManager


class Game:
    """宝石消消乐游戏逻辑类"""

    def __init__(self):
        """初始化游戏"""
        self.grid = []  # 宝石网格
        self.selected_gem = None  # 选中的宝石
        self.score = INITIAL_SCORE  # 当前分数
        self.level = 0  # 当前关卡
        self.moves = MOVE_LIMITS[self.level]  # 剩余移动步数
        self.combo = 0  # 当前连锁数
        self.is_swapping = False  # 是否正在交换宝石
        self.is_processing = False  # 是否正在处理消除和连锁
        self.game_over = False  # 游戏是否结束
        self.level_complete = False  # 关卡是否完成
        self.ui = UI()  # UI 实例
        self.particle_manager = ParticleManager()  # 粒子管理器

        # 初始化网格
        self.initialize_grid()

    def initialize_grid(self):
        """初始化宝石网格"""
        self.grid = []
        for row in range(GRID_SIZE):
            grid_row = []
            for col in range(GRID_SIZE):
                gem = Gem(row, col)
                grid_row.append(gem)
            self.grid.append(grid_row)

        # 确保初始网格没有匹配
        while self.find_matches():
            self.initialize_grid()

    def get_gem_at_position(self, pos: tuple[int, int]) -> Gem | None:
        """
        根据屏幕位置获取宝石
        :param pos: 屏幕坐标 (x, y)
        :return: 宝石对象或 None
        """
        x, y = pos

        # 计算网格起始位置
        start_x = (WINDOW_WIDTH - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2
        start_y = (GRID_HEIGHT - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2

        # 检查是否在网格范围内
        if x < start_x or x >= start_x + GRID_SIZE * (GEM_SIZE + GEM_GAP) or \
           y < start_y or y >= start_y + GRID_SIZE * (GEM_SIZE + GEM_GAP):
            return None

        # 计算宝石所在的行列
        col = (x - start_x) // (GEM_SIZE + GEM_GAP)
        row = (y - start_y) // (GEM_SIZE + GEM_GAP)

        # 确保行列索引有效
        if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
            return self.grid[row][col]

        return None

    def select_gem(self, gem: Gem):
        """选择宝石"""
        self.selected_gem = gem

    def deselect_gem(self):
        """取消选择宝石"""
        self.selected_gem = None

    def swap_gems(self, gem1: Gem, gem2: Gem):
        """
        交换两个宝石
        :param gem1: 第一个宝石
        :param gem2: 第二个宝石
        """
        if self.is_swapping or self.is_processing:
            return

        # 检查是否相邻
        if not self.are_gems_adjacent(gem1, gem2):
            self.deselect_gem()
            return

        self.is_swapping = True

        # 保存原始位置
        original_row1, original_col1 = gem1.row, gem1.col
        original_row2, original_col2 = gem2.row, gem2.col

        # 交换网格中的位置
        self.grid[original_row1][original_col1] = gem2
        self.grid[original_row2][original_col2] = gem1

        # 设置动画目标位置
        gem1.set_position(original_row2, original_col2, animate=True)
        gem2.set_position(original_row1, original_col1, animate=True)

        # 检查交换后是否有匹配（使用临时的简化匹配检测，避免生成特殊宝石）
        matches = self._temp_check_matches()

        if not matches:
            # 如果没有匹配，还原交换
            self.grid[original_row1][original_col1] = gem1
            self.grid[original_row2][original_col2] = gem2

            gem1.set_position(original_row1, original_col1, animate=True)
            gem2.set_position(original_row2, original_col2, animate=True)

        else:
            # 有匹配，消耗步数
            self.moves -= 1

        self.deselect_gem()

    def are_gems_adjacent(self, gem1: Gem, gem2: Gem) -> bool:
        """
        检查两个宝石是否相邻
        :param gem1: 第一个宝石
        :param gem2: 第二个宝石
        :return: 是否相邻
        """
        row_diff = abs(gem1.row - gem2.row)
        col_diff = abs(gem1.col - gem2.col)

        return (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1)

    def find_matches(self) -> list[list[Gem]]:
        """
        查找所有匹配的宝石组合
        :return: 匹配组合列表
        """
        matches = []

        # 重置所有特殊宝石标记，防止累积
        self.reset_special_gems()

        # 查找横向匹配（3个或更多连续相同颜色）
        for row in range(GRID_SIZE):
            current_match = [self.grid[row][0]]
            for col in range(1, GRID_SIZE):
                if self.grid[row][col].gem_type == self.grid[row][col - 1].gem_type:
                    current_match.append(self.grid[row][col])
                else:
                    if len(current_match) >= 3:
                        matches.append(current_match)
                    current_match = [self.grid[row][col]]

            # 检查行末尾的匹配
            if len(current_match) >= 3:
                matches.append(current_match)

        # 查找纵向匹配（3个或更多连续相同颜色）
        for col in range(GRID_SIZE):
            current_match = [self.grid[0][col]]
            for row in range(1, GRID_SIZE):
                if self.grid[row][col].gem_type == self.grid[row - 1][col].gem_type:
                    current_match.append(self.grid[row][col])
                else:
                    if len(current_match) >= 3:
                        matches.append(current_match)
                    current_match = [self.grid[row][col]]

            # 检查列末尾的匹配
            if len(current_match) >= 3:
                matches.append(current_match)

        # 检测特殊宝石生成
        self.check_special_gems()

        return matches

    def _temp_check_matches(self) -> list[list[Gem]]:
        """
        临时的简化匹配检测方法
        只检测基本的横向和纵向匹配，不生成特殊宝石
        用于交换验证阶段
        """
        matches = []

        # 查找横向匹配（3个或更多连续相同颜色）
        for row in range(GRID_SIZE):
            current_match = [self.grid[row][0]]
            for col in range(1, GRID_SIZE):
                if self.grid[row][col].gem_type == self.grid[row][col - 1].gem_type:
                    current_match.append(self.grid[row][col])
                else:
                    if len(current_match) >= 3:
                        matches.append(current_match)
                    current_match = [self.grid[row][col]]

            # 检查行末尾的匹配
            if len(current_match) >= 3:
                matches.append(current_match)

        # 查找纵向匹配（3个或更多连续相同颜色）
        for col in range(GRID_SIZE):
            current_match = [self.grid[0][col]]
            for row in range(1, GRID_SIZE):
                if self.grid[row][col].gem_type == self.grid[row - 1][col].gem_type:
                    current_match.append(self.grid[row][col])
                else:
                    if len(current_match) >= 3:
                        matches.append(current_match)
                    current_match = [self.grid[row][col]]

            # 检查列末尾的匹配
            if len(current_match) >= 3:
                matches.append(current_match)

        return matches

    def reset_special_gems(self):
        """重置所有宝石的特殊标记"""
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                self.grid[row][col].special_type = None

    def check_special_gems(self):
        """检测并生成特殊宝石"""
        # 检测 4 个连续宝石（生成火箭）
        self.check_four_in_a_row()

        # 检测 L/T 形 5 个宝石（生成炸弹）
        self.check_l_or_t_shape()

    def check_four_in_a_row(self):
        """检测横向或纵向 4 个连续相同颜色的宝石"""
        # 检测横向 4 个
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE - 3):
                if (self.grid[row][col].gem_type == self.grid[row][col + 1].gem_type ==
                    self.grid[row][col + 2].gem_type == self.grid[row][col + 3].gem_type):
                    # 生成火箭，清除整行
                    for i in range(4):
                        self.grid[row][col + i].special_type = SPECIAL_GEM_ROCKET

        # 检测纵向 4 个
        for col in range(GRID_SIZE):
            for row in range(GRID_SIZE - 3):
                if (self.grid[row][col].gem_type == self.grid[row + 1][col].gem_type ==
                    self.grid[row + 2][col].gem_type == self.grid[row + 3][col].gem_type):
                    # 生成火箭，清除整列
                    for i in range(4):
                        self.grid[row + i][col].special_type = SPECIAL_GEM_ROCKET

    def check_l_or_t_shape(self):
        """检测 L 形或 T 形的 5 个相同颜色宝石"""
        # 检查所有可能的 L/T 形状
        for row in range(1, GRID_SIZE - 1):
            for col in range(1, GRID_SIZE - 1):
                # 中心宝石
                center_type = self.grid[row][col].gem_type

                # 检查 T 形（横向）
                if (self.grid[row][col - 1].gem_type == center_type and
                    self.grid[row][col + 1].gem_type == center_type and
                    self.grid[row - 1][col].gem_type == center_type and
                    self.grid[row + 1][col].gem_type == center_type):
                    self.grid[row][col].special_type = SPECIAL_GEM_BOMB

                # 检查 L 形
                # L 形有 4 种变体
                # 变体 1：左上
                if (self.grid[row][col - 1].gem_type == center_type and
                    self.grid[row][col + 1].gem_type == center_type and
                    self.grid[row - 1][col].gem_type == center_type):
                    self.grid[row][col].special_type = SPECIAL_GEM_BOMB

                # 变体 2：右上
                if (self.grid[row][col - 1].gem_type == center_type and
                    self.grid[row][col + 1].gem_type == center_type and
                    self.grid[row + 1][col].gem_type == center_type):
                    self.grid[row][col].special_type = SPECIAL_GEM_BOMB

                # 变体 3：左下
                if (self.grid[row][col - 1].gem_type == center_type and
                    self.grid[row - 1][col].gem_type == center_type and
                    self.grid[row + 1][col].gem_type == center_type):
                    self.grid[row][col].special_type = SPECIAL_GEM_BOMB

                # 变体 4：右下
                if (self.grid[row][col + 1].gem_type == center_type and
                    self.grid[row - 1][col].gem_type == center_type and
                    self.grid[row + 1][col].gem_type == center_type):
                    self.grid[row][col].special_type = SPECIAL_GEM_BOMB

        # 检查边缘位置的可能形状
        for i in range(GRID_SIZE):
            # 检查第一行和最后一行
            for j in range(1, GRID_SIZE - 1):
                if i == 0 or i == GRID_SIZE - 1:
                    center_type = self.grid[i][j].gem_type
                    if (self.grid[i][j - 1].gem_type == center_type and
                        self.grid[i][j + 1].gem_type == center_type and
                        self.grid[1 if i == 0 else GRID_SIZE - 2][j].gem_type == center_type):
                        self.grid[i][j].special_type = SPECIAL_GEM_BOMB

            # 检查第一列和最后一列
            for j in range(1, GRID_SIZE - 1):
                if i == 0 or i == GRID_SIZE - 1:
                    center_type = self.grid[j][i].gem_type
                    if (self.grid[j - 1][i].gem_type == center_type and
                        self.grid[j + 1][i].gem_type == center_type and
                        self.grid[j][1 if i == 0 else GRID_SIZE - 2].gem_type == center_type):
                        self.grid[j][i].special_type = SPECIAL_GEM_BOMB

    def remove_matches(self, matches: list[list[Gem]]):
        """
        移除匹配的宝石
        :param matches: 匹配组合列表
        """
        if not matches:
            return

        self.is_processing = True
        self.combo = 0

        # 收集所有需要消除的宝石
        gems_to_remove = set()

        # 处理普通匹配
        for match in matches:
            self.combo += 1
            for gem in match:
                gems_to_remove.add(gem)

                # 触发特殊宝石效果
                if gem.special_type == SPECIAL_GEM_ROCKET:
                    # 火箭效果：清除整行或整列
                    self.trigger_rocket_effect(gem, gems_to_remove)
                elif gem.special_type == SPECIAL_GEM_BOMB:
                    # 炸弹效果：清除 3x3 范围
                    self.trigger_bomb_effect(gem, gems_to_remove)

        # 标记所有需要消除的宝石并创建粒子效果
        for gem in gems_to_remove:
            gem.mark_for_removal()

            # 创建粒子爆炸效果
            x, y = gem.get_position()
            center_x = x + GEM_SIZE // 2
            center_y = y + GEM_SIZE // 2
            color = GEM_COLORS[gem.gem_type]
            self.particle_manager.create_particles(center_x, center_y, color)

        # 计算并添加分数
        base_score = BASE_SCORE * len(gems_to_remove)
        combo_multiplier = COMBO_MULTIPLIER ** max(0, self.combo - 1)
        self.score += base_score * combo_multiplier

        # 检查分数是否达到或超过关卡目标分数
        if self.score >= TARGET_SCORES[self.level]:
            self.level_complete = True

    def trigger_rocket_effect(self, rocket_gem: Gem, gems_to_remove: set):
        """
        触发火箭效果（清除整行或整列）
        :param rocket_gem: 火箭宝石
        :param gems_to_remove: 待消除宝石集合
        """
        row, col = rocket_gem.row, rocket_gem.col

        # 清除整行
        for c in range(GRID_SIZE):
            gems_to_remove.add(self.grid[row][c])

        # 清除整列
        for r in range(GRID_SIZE):
            gems_to_remove.add(self.grid[r][col])

    def trigger_bomb_effect(self, bomb_gem: Gem, gems_to_remove: set):
        """
        触发炸弹效果（清除 3x3 范围）
        :param bomb_gem: 炸弹宝石
        :param gems_to_remove: 待消除宝石集合
        """
        center_row, center_col = bomb_gem.row, bomb_gem.col

        # 清除 3x3 范围内的所有宝石
        for row_offset in [-1, 0, 1]:
            for col_offset in [-1, 0, 1]:
                row = center_row + row_offset
                col = center_col + col_offset

                if 0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE:
                    gems_to_remove.add(self.grid[row][col])

    def drop_gems(self):
        """处理宝石下落"""
        for col in range(GRID_SIZE):
            write_pos = GRID_SIZE - 1

            # 从下往上移动宝石
            for row in range(GRID_SIZE - 1, -1, -1):
                if not self.grid[row][col].is_being_removed:
                    if row != write_pos:
                        # 移动宝石到新位置
                        self.grid[write_pos][col] = self.grid[row][col]
                        self.grid[write_pos][col].set_position(write_pos, col, animate=True)

                    write_pos -= 1

            # 在顶部生成新宝石
            for row in range(write_pos, -1, -1):
                new_gem = Gem(row, col)
                # 设置目标位置为实际位置，实现从顶部下落的效果
                new_gem.row = -1 - row  # 从屏幕上方开始
                new_gem.target_row = row
                self.grid[row][col] = new_gem

    def update(self):
        """更新游戏状态"""
        if self.game_over or self.level_complete:
            return

        # 更新所有宝石
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                self.grid[row][col].update()

        # 更新粒子效果
        self.particle_manager.update()

        # 检查交换是否完成
        if self.is_swapping:
            all_reached_target = True
            for row in range(GRID_SIZE):
                for col in range(GRID_SIZE):
                    if self.grid[row][col].row != self.grid[row][col].target_row or \
                       self.grid[row][col].col != self.grid[row][col].target_col:
                        all_reached_target = False
                        break
                if not all_reached_target:
                    break

            if all_reached_target:
                self.is_swapping = False
                # 检查是否有匹配
                matches = self.find_matches()
                if matches:
                    self.remove_matches(matches)

        # 检查是否正在处理消除
        if self.is_processing:
            # 等待闪烁动画完成
            all_removed = True
            for row in range(GRID_SIZE):
                for col in range(GRID_SIZE):
                    if self.grid[row][col].is_being_removed:
                        if self.grid[row][col].flash_frame < FLASH_DURATION * 2:
                            all_removed = False
                        # else:
                        #     # 清除已完成闪烁的宝石
                        #     self.grid[row][col].is_being_removed = False

            if all_removed:
                # 处理宝石下落
                self.drop_gems()
                self.is_processing = False

                # 检查下落是否完成
                self.check_drop_complete()

    def check_drop_complete(self):
        """检查宝石下落是否完成"""
        all_reached_target = True
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                if self.grid[row][col].row != self.grid[row][col].target_row:
                    all_reached_target = False
                    break
            if not all_reached_target:
                break

        if all_reached_target:
            # 检查下落完成后是否有新的匹配
            matches = self.find_matches()
            if matches:
                self.remove_matches(matches)
            else:
                # 没有匹配，检查关卡是否完成
                self.check_level_complete()

    def check_level_complete(self):
        """检查关卡是否完成"""
        if self.score >= TARGET_SCORES[self.level]:
            self.level_complete = True
        elif self.moves <= 0:
            self.game_over = True

    def next_level(self):
        """进入下一关"""
        if self.level < len(TARGET_SCORES) - 1:
            self.level += 1
            self.moves = MOVE_LIMITS[self.level]
            self.level_complete = False
            self.initialize_grid()
        else:
            # 所有关卡已完成
            self.game_over = True

    def restart(self):
        """重新开始游戏"""
        self.score = INITIAL_SCORE
        self.level = 0
        self.moves = MOVE_LIMITS[self.level]
        self.combo = 0
        self.is_swapping = False
        self.is_processing = False
        self.game_over = False
        self.level_complete = False
        self.selected_gem = None
        self.initialize_grid()

    def handle_mouse_click(self, pos: tuple[int, int]):
        """
        处理鼠标点击事件
        :param pos: 鼠标位置
        """
        if self.game_over:
            if self.ui.is_restart_button_clicked(pos):
                self.restart()
            return

        if self.level_complete:
            if self.ui.is_continue_button_clicked(pos):
                self.next_level()
            return

        if self.is_swapping or self.is_processing:
            return

        clicked_gem = self.get_gem_at_position(pos)

        if clicked_gem:
            if self.selected_gem is None:
                # 选择第一个宝石
                self.select_gem(clicked_gem)
            elif self.selected_gem == clicked_gem:
                # 取消选择当前宝石
                self.deselect_gem()
            else:
                # 尝试交换两个宝石
                self.swap_gems(self.selected_gem, clicked_gem)

    def draw(self, surface: pygame.Surface):
        """
        绘制游戏界面
        :param surface: 绘制表面
        """
        # 绘制背景
        surface.fill(BACKGROUND_COLOR)

        # 绘制网格背景
        start_x = (WINDOW_WIDTH - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2
        start_y = (GRID_HEIGHT - (GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP)) // 2
        grid_width = GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP
        grid_height = GRID_SIZE * (GEM_SIZE + GEM_GAP) - GEM_GAP
        pygame.draw.rect(surface, GRID_BACKGROUND_COLOR, (start_x, start_y, grid_width, grid_height),
                         border_radius=GEM_RADIUS)

        # 绘制所有宝石
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                self.grid[row][col].draw(surface)

        # 绘制粒子效果
        self.particle_manager.draw(surface)

        # 绘制选中宝石的高亮效果
        if self.selected_gem:
            x, y = self.selected_gem.get_position()
            pygame.draw.rect(surface, (255, 255, 0), (x - 2, y - 2, GEM_SIZE + 4, GEM_SIZE + 4), 3,
                             border_radius=GEM_RADIUS)

        # 绘制 UI
        self.ui.draw(surface, self.score, TARGET_SCORES[self.level], self.moves, self.combo)

        # 绘制游戏结束界面
        if self.game_over:
            self.ui.draw_game_over(surface, self.score, self.score >= TARGET_SCORES[self.level] and self.moves >= 0)

        # 绘制关卡完成界面
        if self.level_complete:
            self.ui.draw_level_complete(surface, self.score, self.level + 2)  # +2 因为关卡从1开始