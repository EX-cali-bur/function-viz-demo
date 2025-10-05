# Function Visualization Demo

## 🎯 项目简介

这是一个专注于数学函数可视化的开源项目，通过动态GIF和交互式图表，将抽象的数学概念以直观、优雅的方式呈现。项目包含三个核心可视化模块：泰勒展开、傅里叶级数和黄金分割螺旋。

## 📊 项目预览

| 模块 | 预览图 | 交互链接 | 关键词 |
|------|--------|----------|--------|
| **泰勒展开** | ![泰勒展开](./taylor_viz/taylor_series.gif) | [交互式图表](./taylor_viz/taylor_interactive.html) | 泰勒级数、sin(x)、多项式逼近、误差分析 |
| **傅里叶级数** | ![傅里叶级数](./fourier_viz/fourier_square_wave.gif) | [交互式图表](./fourier_viz/fourier_interactive.html) | 傅里叶分析、方波、谐波叠加、吉布斯现象 |
| **黄金螺旋** | ![黄金螺旋](./golden_viz/golden_spiral.gif) | [交互式图表](./golden_viz/golden_interactive.html) | 黄金分割、φ、螺旋线、几何美学 |

## 🚀 快速开始

### 1. 泰勒展开可视化
- **动态GIF**: 4秒动画展示sin(x)的1/3/5/7阶泰勒展开
- **交互功能**: 滑条控制1-9阶，实时误差计算
- **数学原理**: 泰勒级数逼近理论

### 2. 傅里叶级数可视化  
- **动态GIF**: 1-21次谐波叠加成方波的构建过程
- **交互功能**: 谐波次数控制，吉布斯现象观察
- **数学原理**: 傅里叶分析和信号分解

### 3. 黄金分割螺旋可视化
- **动态GIF**: 旋转的黄金分割螺旋线动画
- **交互功能**: 旋转角度、圈数、线宽调节
- **数学原理**: 黄金比例φ的几何应用

## 🛠️ 技术特色

### 核心技术栈
- **Python**: matplotlib, numpy - 动态GIF生成
- **JavaScript**: Plotly.js - 交互式图表
- **HTML/CSS**: 响应式界面设计
- **视觉设计**: 温暖米色主题，深林绿强调色

### 设计亮点
- **高分辨率**: 300 DPI清晰画质
- **响应式**: 适配桌面和移动设备
- **交互友好**: 滑条控制，实时反馈
- **教育导向**: 数学概念可视化解释

## 📁 项目结构

```
function-viz-demo/
├── taylor_viz/           # 泰勒展开可视化
│   ├── taylor_series.py      # Python源码
│   ├── taylor_interactive.html  # 交互式图表
│   ├── taylor_series.gif     # 动态演示GIF
│   └── README.md            # 模块文档
├── fourier_viz/           # 傅里叶级数可视化
│   ├── fourier_square_wave.py  # Python源码
│   ├── fourier_interactive.html  # 交互式图表
│   ├── fourier_square_wave.gif  # 动态演示GIF
│   └── README.md            # 模块文档
├── golden_viz/        # 黄金分割螺旋可视化
│   ├── golden_spiral.py      # Python源码
│   ├── golden_interactive.html  # 交互式图表
│   ├── golden_spiral.gif     # 动态演示GIF
│   └── README.md            # 模块文档
├── README.md            # 总项目文档
├── project_summary.md   # 项目说明
└── feishu_share.md      # 分享文案
```

## 🎯 使用场景

### 教育领域
- **高等数学教学**: 泰勒展开、傅里叶分析
- **工程数学**: 信号处理、函数逼近
- **计算机图形学**: 螺旋线生成、黄金分割
- **自学提升**: 数学概念可视化理解

### 科研应用
- **算法演示**: 数学近似算法效果展示
- **论文插图**: 高质量数学可视化图表
- **学术报告**: 动态演示增强表达效果

## 📜 许可证

**MIT License** - 可自由使用、修改和分发

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进项目！

---

<div align="center">
  <p><strong>Function Visualization Demo</strong></p>
  <p>让数学之美触手可及 ✨</p>
  <p>
    <a href="./taylor_viz/">泰勒展开</a> • 
    <a href="./fourier_viz/">傅里叶级数</a> • 
    <a href="./golden_viz/">黄金螺旋</a>
  </p>
</div>