"""
宝石消消乐游戏配置文件
"""

# 游戏窗口设置
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 700
GRID_HEIGHT = WINDOW_HEIGHT - 100  # 底部留100像素作为UI区域

# 网格设置
GRID_SIZE = 8  # 8x8网格
GEM_SIZE = 60  # 每个宝石的大小
GEM_GAP = 2  # 宝石之间的间隙
GEM_RADIUS = 8  # 宝石圆角半径

# 颜色设置
BACKGROUND_COLOR = (50, 50, 70)
GRID_BACKGROUND_COLOR = (60, 60, 90)
GEM_COLORS = [
    (255, 0, 0),      # 红色
    (0, 255, 0),      # 绿色
    (0, 0, 255),      # 蓝色
    (255, 255, 0),    # 黄色
    (255, 165, 0),    # 橙色
    (128, 0, 128)     # 紫色
]

# 游戏设置
FPS = 60
INITIAL_SCORE = 0
TARGET_SCORES = [1000, 3000, 6000, 10000, 15000]  # 各关卡目标分数
MOVE_LIMITS = [30, 25, 20, 18, 15]  # 各关卡移动步数限制

# 特殊宝石类型
SPECIAL_GEM_ROCKET = "rocket"
SPECIAL_GEM_BOMB = "bomb"

# 分数设置
BASE_SCORE = 50  # 基础消除分数
COMBO_MULTIPLIER = 2  # 连锁倍数

# 动画参数
DROP_SPEED = 0.5  # 宝石下落速度
SWAP_SPEED = 0.3  # 宝石交换速度（降低速度以便看到动画）
FLASH_DURATION = 3  # 消除闪烁帧数

# 粒子效果参数
PARTICLE_COUNT = 10  # 每个宝石消除时的粒子数量
PARTICLE_SPEED = 2  # 粒子移动速度
PARTICLE_LIFETIME = 30  # 粒子生命周期（帧数）