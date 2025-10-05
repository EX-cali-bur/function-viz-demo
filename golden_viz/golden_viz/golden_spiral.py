import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import math

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 设置视觉风格 - 温暖米色背景搭配深林绿
plt.style.use('default')
BG_COLOR = '#F5F3F0'  # 温暖米色背景
PRIMARY_COLOR = '#2F4F4F'  # 深林绿
ACCENT_COLOR = '#8B4513'  # 棕色强调
GRID_COLOR = '#E8E6E3'  # 浅灰色网格

# 黄金分割比例
PHI = (1 + math.sqrt(5)) / 2  # 约等于1.618

def golden_spiral_points(n_points=1000, max_theta=4*np.pi):
    """生成黄金分割螺旋的点
    使用极坐标方程：r = a * e^(b * θ)
    其中 b = ln(φ) / (π/2) 确保每90度旋转时半径增长φ倍
    """
    theta = np.linspace(0, max_theta, n_points)
    # 黄金螺旋参数
    b = np.log(PHI) / (np.pi / 2)
    r = np.exp(b * theta)
    
    # 转换为笛卡尔坐标
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    return x, y, theta, r

def animate(frame):
    """动画函数 - 旋转的螺旋线"""
    ax.clear()
    
    # 设置背景颜色
    ax.set_facecolor(BG_COLOR)
    fig.patch.set_facecolor(BG_COLOR)
    
    # 绘制坐标轴
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(PRIMARY_COLOR)
    ax.spines['bottom'].set_color(PRIMARY_COLOR)
    
    # 绘制网格
    ax.grid(True, alpha=0.3, color=GRID_COLOR)
    
    # 计算旋转角度
    rotation_angle = frame * 0.2  # 每帧旋转0.2弧度
    
    # 生成螺旋线数据
    x, y, theta, r = golden_spiral_points()
    
    # 应用旋转变换
    x_rot = x * np.cos(rotation_angle) - y * np.sin(rotation_angle)
    y_rot = x * np.sin(rotation_angle) + y * np.cos(rotation_angle)
    
    # 绘制螺旋线
    ax.plot(x_rot, y_rot, color=PRIMARY_COLOR, linewidth=3, alpha=0.8)
    
    # 添加黄金矩形（可选）
    if frame % 30 < 15:  # 间歇性显示黄金矩形
        draw_golden_rectangles(ax, rotation_angle)
    
    # 添加标题和标签
    ax.set_title('黄金分割螺旋可视化', 
                fontsize=16, color=PRIMARY_COLOR, fontweight='bold', pad=20)
    ax.set_xlabel('X 轴', fontsize=12, color=PRIMARY_COLOR)
    ax.set_ylabel('Y 轴', fontsize=12, color=PRIMARY_COLOR)
    
    # 设置坐标轴范围
    max_range = max(np.max(np.abs(x_rot)), np.max(np.abs(y_rot))) * 1.1
    ax.set_xlim(-max_range, max_range)
    ax.set_ylim(-max_range, max_range)
    
    # 保持坐标轴比例
    ax.set_aspect('equal')
    
    # 添加旋转信息显示
    rotation_deg = math.degrees(rotation_angle)
    ax.text(0.02, 0.98, f'旋转角度: {rotation_deg:.1f}°', 
            transform=ax.transAxes, fontsize=12, fontweight='bold',
            verticalalignment='top', color=ACCENT_COLOR,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    
    # 添加黄金比例信息
    ax.text(0.98, 0.02, f'φ = {PHI:.6f}', 
            transform=ax.transAxes, fontsize=11, fontweight='bold',
            horizontalalignment='right', color=ACCENT_COLOR,
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

def draw_golden_rectangles(ax, rotation_angle):
    """绘制黄金矩形序列"""
    # 黄金矩形的边长序列
    sizes = []
    current_size = 1
    for i in range(6):  # 绘制6个矩形
        sizes.append(current_size)
        current_size /= PHI
    
    # 绘制矩形
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFE66D', '#FF8A80']
    
    for i, size in enumerate(sizes):
        rect = plt.Rectangle((0, 0), size, size, 
                           linewidth=2, edgecolor=colors[i % len(colors)], 
                           facecolor='none', alpha=0.6)
        
        # 应用旋转变换
        import matplotlib.transforms as transforms
        trans = transforms.Affine2D().rotate(rotation_angle + i * math.pi/2) + ax.transData
        rect.set_transform(trans)
        ax.add_patch(rect)

# 创建图形和数据
fig, ax = plt.subplots(figsize=(8, 6), dpi=120)

# 创建动画
anim = animation.FuncAnimation(fig, animate, frames=60, interval=100, blit=False)

# 保存为GIF
print("正在生成黄金分割螺旋动画...")
anim.save('/mnt/okcomputer/output/golden_viz/golden_spiral.gif', 
          writer='pillow', fps=15, dpi=120)

print("黄金分割螺旋GIF已生成完成！")
plt.close(fig)