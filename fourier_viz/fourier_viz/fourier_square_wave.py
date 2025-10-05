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

# 方波傅里叶级数计算
def fourier_square_wave(x, n_harmonics):
    """计算方波的傅里叶级数近似
    方波的傅里叶级数：4/π * [sin(x) + sin(3x)/3 + sin(5x)/5 + ...]
    """
    result = np.zeros_like(x)
    for i in range(n_harmonics):
        n = 2 * i + 1  # 只使用奇数次谐波
        result += (4 / np.pi) * np.sin(n * x) / n
    return result

def animate(frame):
    """动画函数"""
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
    
    # 计算当前帧的谐波次数 (1到21次)
    current_harmonics = min(frame // 3 + 1, 21)  # 每3帧增加一次谐波
    
    # 绘制理想方波（参考）
    y_square = np.sign(np.sin(x))  # 理想方波
    ax.plot(x, y_square, color=PRIMARY_COLOR, linewidth=2, 
            label='理想方波', alpha=0.6, linestyle='--')
    
    # 计算并绘制傅里叶级数近似
    y_fourier = fourier_square_wave(x, current_harmonics)
    
    # 使用渐变色
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFE66D', '#FF8A80']
    color_idx = min((current_harmonics - 1) // 4, len(colors) - 1)
    
    ax.plot(x, y_fourier, color=colors[color_idx], linewidth=3, 
            label=f'傅里叶级数 ({current_harmonics}次谐波)', alpha=0.9)
    
    # 添加标题和标签
    ax.set_title('傅里叶级数可视化 - 方波近似', 
                fontsize=16, color=PRIMARY_COLOR, fontweight='bold', pad=20)
    ax.set_xlabel('时间', fontsize=12, color=PRIMARY_COLOR)
    ax.set_ylabel('幅值', fontsize=12, color=PRIMARY_COLOR)
    
    # 添加图例
    ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True,
              facecolor='white', edgecolor=PRIMARY_COLOR)
    
    # 设置坐标轴范围
    ax.set_xlim(0, 4 * np.pi)
    ax.set_ylim(-1.5, 1.5)
    
    # 添加当前谐波次数显示
    ax.text(0.02, 0.98, f'谐波次数: {current_harmonics}', 
            transform=ax.transAxes, fontsize=12, fontweight='bold',
            verticalalignment='top', color=ACCENT_COLOR,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    
    # 添加吉布斯现象说明
    if current_harmonics > 5:
        ax.text(0.98, 0.02, '注意吉布斯现象', 
                transform=ax.transAxes, fontsize=10, fontweight='bold',
                horizontalalignment='right', color='#FF6B6B',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

# 创建图形和数据
fig, ax = plt.subplots(figsize=(8, 6), dpi=120)
x = np.linspace(0, 4 * np.pi, 1000)

# 创建动画
anim = animation.FuncAnimation(fig, animate, frames=63, interval=100, blit=False)

# 保存为GIF
print("正在生成傅里叶级数动画...")
anim.save('/mnt/okcomputer/output/fourier_viz/fourier_square_wave.gif', 
          writer='pillow', fps=15, dpi=120)

print("傅里叶级数GIF已生成完成！")
plt.close(fig)