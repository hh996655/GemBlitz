"""
粒子效果模块
用于实现宝石消除时的粒子爆炸效果
"""

import pygame
import random
from config import *


class Particle:
    """粒子类"""

    def __init__(self, x: int, y: int, color: tuple[int, int, int]):
        """
        初始化粒子
        :param x: 初始 x 坐标
        :param y: 初始 y 坐标
        :param color: 粒子颜色
        """
        self.x = x
        self.y = y
        self.color = color

        # 随机方向和速度
        angle = random.uniform(0, 2 * 3.14159)
        speed = random.uniform(0.5, PARTICLE_SPEED)
        self.vx = speed * 3.14159 * angle
        self.vy = speed * 3.14159 * angle

        # 粒子大小
        self.size = random.uniform(2, 6)

        # 生命周期
        self.lifetime = PARTICLE_LIFETIME
        self.max_lifetime = PARTICLE_LIFETIME

    def update(self) -> bool:
        """
        更新粒子状态
        :return: 是否需要被移除
        """
        # 更新位置
        self.x += self.vx
        self.y += self.vy

        # 减少生命周期
        self.lifetime -= 1

        # 返回是否需要移除
        return self.lifetime <= 0

    def draw(self, surface: pygame.Surface):
        """
        在指定表面上绘制粒子
        :param surface: 绘制表面
        """
        # 根据生命周期调整透明度
        alpha = int(255 * (self.lifetime / self.max_lifetime))

        # 创建带有透明度的颜色
        color_with_alpha = self.color + (alpha,)

        # 创建临时表面绘制粒子
        particle_surface = pygame.Surface((int(self.size * 2), int(self.size * 2)), pygame.SRCALPHA)

        # 绘制圆形粒子
        pygame.draw.circle(
            particle_surface,
            color_with_alpha,
            (int(self.size), int(self.size)),
            int(self.size)
        )

        # 绘制到目标表面
        surface.blit(particle_surface, (self.x - self.size, self.y - self.size))


class ParticleManager:
    """粒子管理器类"""

    def __init__(self):
        """初始化粒子管理器"""
        self.particles = []

    def create_particles(self, x: int, y: int, color: tuple[int, int, int]):
        """
        创建粒子效果
        :param x: 粒子效果中心 x 坐标
        :param y: 粒子效果中心 y 坐标
        :param color: 粒子颜色
        """
        for _ in range(PARTICLE_COUNT):
            self.particles.append(Particle(x, y, color))

    def update(self):
        """更新所有粒子状态"""
        # 使用列表推导式过滤需要移除的粒子
        self.particles = [particle for particle in self.particles if not particle.update()]

    def draw(self, surface: pygame.Surface):
        """
        绘制所有粒子
        :param surface: 绘制表面
        """
        for particle in self.particles:
            particle.draw(surface)

    def clear(self):
        """清除所有粒子"""
        self.particles.clear()