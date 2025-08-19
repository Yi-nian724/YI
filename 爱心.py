import pygame
import math
import random
import sys

# 初始化pygame
pygame.init()

# 设置窗口参数
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("星空背景动态爱心")

# 定义颜色
BACKGROUND_COLOR = (0, 0, 0)  # 黑色背景
STAR_COLORS = [(255, 255, 200), (200, 200, 255), (255, 255, 255)]  # 星星颜色：白、黄、蓝白
HEART_COLORS = [
    (255, 0, 0),  # 红色
    (255, 105, 180),  # 热粉色
    (255, 20, 147),  # 深粉色
    (255, 192, 203),  # 粉色
    (220, 20, 60)  # 深红
]


class Star:
    """
    星星类，用于创建星空背景效果
    """

    def __init__(self):
        """
        初始化星星属性
        """
        self.x = random.randint(0, WIDTH)  # 随机x坐标
        self.y = random.randint(0, HEIGHT)  # 随机y坐标
        self.color = random.choice(STAR_COLORS)  # 随机颜色
        self.size = random.uniform(0.5, 3)  # 随机大小
        self.brightness = random.uniform(0.3, 1.0)  # 随机亮度
        self.twinkle_speed = random.uniform(0.02, 0.05)  # 闪烁速度

    def update(self, time):
        """
        更新星星状态（闪烁效果）
        :param time: 当前时间，用于计算闪烁
        """
        # 使用正弦函数创建闪烁效果
        self.brightness = 0.5 + 0.5 * math.sin(time * self.twinkle_speed)

    def draw(self, surface):
        """
        绘制星星
        :param surface: 绘制表面
        """
        # 根据亮度调整颜色
        r = int(self.color[0] * self.brightness)
        g = int(self.color[1] * self.brightness)
        b = int(self.color[2] * self.brightness)
        bright_color = (r, g, b)

        # 绘制星星（圆形）
        pygame.draw.circle(surface, bright_color, (int(self.x), int(self.y)), self.size)


class Particle:
    """
    爱心粒子类，用于表示爱心中的每一个动态粒子
    """

    def __init__(self, x, y, color):
        """
        初始化粒子
        :param x: 粒子的x坐标
        :param y: 粒子的y坐标
        :param color: 粒子的颜色
        """
        self.x = x
        self.y = y
        self.original_x = x
        self.original_y = y
        self.color = color
        self.size = random.randint(2, 6)  # 随机粒子大小
        self.speed = random.uniform(0.5, 2.5)  # 随机移动速度
        self.angle = random.uniform(0, 2 * math.pi)  # 随机初始角度
        self.distance = random.uniform(5, 40)  # 围绕中心点的运动半径
        self.life = random.randint(80, 150)  # 粒子生命周期

    def update(self, time):
        """
        更新粒子状态
        :param time: 当前时间，用于计算波动效果
        """
        # 粒子围绕原始位置做圆周运动，形成动态效果
        self.x = self.original_x + math.sin(time * self.speed + self.angle) * self.distance
        self.y = self.original_y + math.cos(time * self.speed + self.angle) * self.distance

        # 减少生命周期
        self.life -= 0.5

    def draw(self, surface):
        """
        在屏幕上绘制粒子
        :param surface: 绘制表面
        """
        if self.life > 0:
            # 根据生命周期调整透明度
            alpha = min(255, self.life * 2)
            particle_color = (self.color[0], self.color[1], self.color[2])
            pygame.draw.circle(surface, particle_color, (int(self.x), int(self.y)), self.size)


def generate_heart_particles():
    """
    生成爱心形状的粒子
    使用爱心的参数方程生成粒子分布
    :return: 粒子列表
    """
    particles = []

    # 爱心参数方程的缩放因子
    scale = 12

    # 生成爱心轮廓上的粒子
    for i in range(0, 360, 2):  # 每2度生成一个点
        angle = math.radians(i)

        # 爱心的参数方程
        x = scale * 16 * (math.sin(angle) ** 3)
        y = -scale * (13 * math.cos(angle) - 5 * math.cos(2 * angle) - 2 * math.cos(3 * angle) - math.cos(4 * angle))

        # 调整坐标到屏幕中心
        x += WIDTH // 2
        y += HEIGHT // 2 - 20

        # 为每个点创建粒子
        color = random.choice(HEART_COLORS)
        particles.append(Particle(x, y, color))

    # 在爱心内部生成随机粒子以增加密度和立体感
    for _ in range(300):
        # 使用极坐标方法在爱心范围内生成随机点
        angle = random.uniform(0, 2 * math.pi)
        radius = random.uniform(0, scale * 8)

        x = radius * math.cos(angle)
        y = radius * math.sin(angle)

        # 检查点是否在合理范围内
        if abs(x) < scale * 16 and abs(y) < scale * 16:
            # 调整坐标到屏幕中心
            x += WIDTH // 2 + random.uniform(-30, 30)
            y += HEIGHT // 2 - 20 + random.uniform(-30, 30)

            color = random.choice(HEART_COLORS)
            particles.append(Particle(x, y, color))

    return particles


def create_stars(count):
    """
    创建星空背景
    :param count: 星星数量
    :return: 星星列表
    """
    stars = []
    for _ in range(count):
        stars.append(Star())
    return stars


def main():
    """
    主函数，控制整个程序运行
    """
    # 创建星空背景
    stars = create_stars(200)

    # 生成爱心粒子
    particles = generate_heart_particles()

    # 控制帧率
    clock = pygame.time.Clock()

    # 时间变量，用于动画效果
    time = 0

    # 主循环
    running = True
    while running:
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    # 按空格键重新生成粒子
                    particles = generate_heart_particles()

        # 填充背景为黑色
        screen.fill(BACKGROUND_COLOR)

        # 更新时间
        time += 0.05

        # 更新和绘制星空背景
        for star in stars:
            star.update(time)
            star.draw(screen)

        # 更新和绘制所有爱心粒子
        for particle in particles[:]:  # 使用切片复制避免迭代时修改列表
            particle.update(time)
            particle.draw(screen)

            # 移除生命周期结束的粒子并添加新粒子
            if particle.life <= 0:
                particles.remove(particle)
                # 添加新粒子以维持数量
                if len(particles) < 400:
                    color = random.choice(HEART_COLORS)
                    # 在爱心区域附近随机生成新粒子
                    x = random.randint(WIDTH // 2 - 150, WIDTH // 2 + 150)
                    y = random.randint(HEIGHT // 2 - 150, HEIGHT // 2 + 100)
                    particles.append(Particle(x, y, color))

        # 添加标题文字
        font = pygame.font.SysFont('Arial', 36, bold=True)
        title = font.render('Starry Heart', True, (255, 105, 180))
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 30))

        # 添加副标题
        subtitle_font = pygame.font.SysFont('Arial', 24)
        subtitle = subtitle_font.render('星空下的爱心', True, (255, 182, 193))
        screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 80))

        # 添加操作提示
        font_small = pygame.font.SysFont('Arial', 18)
        hint1 = font_small.render('Press SPACE to regenerate particles', True, (200, 200, 200))
        hint2 = font_small.render('Press ESC to exit', True, (200, 200, 200))
        screen.blit(hint1, (WIDTH // 2 - hint1.get_width() // 2, HEIGHT - 60))
        screen.blit(hint2, (WIDTH // 2 - hint2.get_width() // 2, HEIGHT - 30))

        # 更新显示
        pygame.display.flip()

        # 控制帧率（60 FPS）
        clock.tick(60)

    # 退出pygame
    pygame.quit()
    sys.exit()


# 运行程序
if __name__ == "__main__":
    """
    程序入口点
    调用主函数开始执行
    """
    main()
