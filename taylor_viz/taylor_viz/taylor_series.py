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

# 泰勒展开函数计算
def taylor_sin(x, n):
    """计算sin(x)的n阶泰勒展开"""
    result = 0
    for i in range(n + 1):
        term = ((-1) ** i) * (x ** (2 * i + 1)) / math.factorial(2 * i + 1)
        result += term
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
    
    # 绘制原始函数
    ax.plot(x, y_sin, color=PRIMARY_COLOR, linewidth=2.5, label='sin(x)', alpha=0.8)
    
    # 根据帧数选择泰勒展开的阶数
    orders = [1, 3, 5, 7]
    current_order_idx = frame // 15  # 每15帧切换一次阶数
    current_order = orders[min(current_order_idx, len(orders) - 1)]
    
    # 计算并绘制泰勒展开
    y_taylor = taylor_sin(x, current_order)
    
    # 使用渐变色
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    color_idx = min(current_order_idx, len(colors) - 1)
    
    ax.plot(x, y_taylor, color=colors[color_idx], linewidth=3, 
            label=f'泰勒展开 (n={current_order})', alpha=0.9)
    
    # 添加标题和标签
    ax.set_title('泰勒展开可视化 - sin(x) 的近似', 
                fontsize=16, color=PRIMARY_COLOR, fontweight='bold', pad=20)
    ax.set_xlabel('x', fontsize=12, color=PRIMARY_COLOR)
    ax.set_ylabel('y', fontsize=12, color=PRIMARY_COLOR)
    
    # 添加图例
    ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True,
              facecolor='white', edgecolor=PRIMARY_COLOR)
    
    # 设置坐标轴范围
    ax.set_xlim(-4, 4)
    ax.set_ylim(-2, 2)
    
    # 添加当前阶数显示
    ax.text(0.02, 0.98, f'当前阶数: {current_order}', 
            transform=ax.transAxes, fontsize=12, fontweight='bold',
            verticalalignment='top', color=ACCENT_COLOR,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

# 创建图形和数据
fig, ax = plt.subplots(figsize=(8, 6), dpi=120)
x = np.linspace(-4, 4, 1000)
y_sin = np.sin(x)

# 创建动画
anim = animation.FuncAnimation(fig, animate, frames=60, interval=100, blit=False)

# 保存为GIF
print("正在生成泰勒展开动画...")
anim.save('/mnt/okcomputer/output/taylor_viz/taylor_series.gif', 
          writer='pillow', fps=15, dpi=120)

print("泰勒展开GIF已生成完成！")
plt.close(fig)