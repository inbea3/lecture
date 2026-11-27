from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle


ROOT = Path("/root/autodl-tmp/has_robot_pilot/figures")
OUT = ROOT
REGULAR = font_manager.FontProperties(fname=str(ROOT / "msyh.ttc"))
BOLD = font_manager.FontProperties(fname=str(ROOT / "msyhbd.ttc"))

NAVY = "#243B53"
BLUE = "#3E7CB1"
TEAL = "#2A9D8F"
AMBER = "#E9C46A"
CORAL = "#E76F51"
INK = "#1F2933"
MUTED = "#61707D"
LINE = "#9AA8B2"
PAPER = "#FFFFFF"
PALE_BLUE = "#EAF2F8"
PALE_TEAL = "#E8F5F2"
PALE_AMBER = "#FFF7DF"
PALE_CORAL = "#FCEDE8"
PALE_GRAY = "#F4F6F8"


def canvas(width=7.2, height=3.6):
    fig, ax = plt.subplots(figsize=(width, height), dpi=320)
    fig.patch.set_facecolor(PAPER)
    ax.set_facecolor(PAPER)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    return fig, ax


def label(ax, x, y, text, size=9, color=INK, bold=False, ha="center", va="center", **kwargs):
    ax.text(
        x, y, text,
        fontproperties=BOLD if bold else REGULAR,
        fontsize=size, color=color, ha=ha, va=va,
        linespacing=1.25, **kwargs,
    )


def rounded(ax, x, y, w, h, text, fill, edge, size=8.4, lw=1.0, radius=0.012):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.008,rounding_size={radius}",
        facecolor=fill, edgecolor=edge, linewidth=lw,
    )
    ax.add_patch(p)
    label(ax, x + w / 2, y + h / 2, text, size=size)
    return p


def arrow(ax, start, end, color=MUTED, lw=1.1, rad=0.0, style="-|>"):
    p = FancyArrowPatch(
        start, end,
        arrowstyle=style,
        mutation_scale=10,
        linewidth=lw,
        color=color,
        connectionstyle=f"arc3,rad={rad}",
        shrinkA=1.5,
        shrinkB=1.5,
    )
    ax.add_patch(p)
    return p


def step_badge(ax, x, y, n, color=BLUE):
    c = Circle((x, y), 0.019, facecolor=color, edgecolor="none")
    ax.add_patch(c)
    label(ax, x, y, str(n), size=7.3, color=PAPER, bold=True)


def save(fig, name):
    fig.savefig(OUT / name, dpi=320, bbox_inches="tight", pad_inches=0.03, facecolor=PAPER)
    plt.close(fig)


def research_route():
    fig, ax = canvas(7.2, 3.65)
    # Phase headers
    phases = [
        (0.035, 0.815, 0.29, "数据与任务", BLUE, PALE_BLUE),
        (0.355, 0.815, 0.29, "表征与学习", TEAL, PALE_TEAL),
        (0.675, 0.815, 0.29, "评价与结论", CORAL, PALE_CORAL),
    ]
    for x, y, w, text, edge, fill in phases:
        ax.add_patch(Rectangle((x, y), w, 0.055, facecolor=fill, edgecolor="none"))
        ax.add_patch(Rectangle((x, y), 0.008, 0.055, facecolor=edge, edgecolor="none"))
        label(ax, x + 0.024, y + 0.0275, text, size=9.2, color=edge, bold=True, ha="left")

    steps = [
        (0.04, 0.57, 0.13, 0.16, "帧级审计\n恢复完整轨迹", BLUE, PALE_BLUE),
        (0.19, 0.57, 0.13, 0.16, "物体归并\n构造严格划分", BLUE, PALE_BLUE),
        (0.36, 0.57, 0.13, 0.16, "空间统计与\n时序特征", TEAL, PALE_TEAL),
        (0.51, 0.57, 0.13, 0.16, "已知物体\n监督预训练", TEAL, PALE_TEAL),
        (0.68, 0.57, 0.13, 0.16, "Reptile\n元任务训练", CORAL, PALE_CORAL),
        (0.83, 0.57, 0.13, 0.16, "未见物体\nK-shot适应", CORAL, PALE_CORAL),
    ]
    for i, (x, y, w, h, text, edge, fill) in enumerate(steps, start=1):
        rounded(ax, x, y, w, h, text, fill, edge, size=7.9)
        step_badge(ax, x + 0.016, y + h - 0.012, i, edge)
        if i < len(steps):
            nx = steps[i][0]
            arrow(ax, (x + w, y + h / 2), (nx, y + h / 2))

    # Evidence outputs
    rounded(ax, 0.12, 0.23, 0.20, 0.13, "数据完整性与\n无泄漏episode", PALE_GRAY, LINE, size=7.8)
    rounded(ax, 0.40, 0.23, 0.20, 0.13, "强监督对照与\n结构消融证据", PALE_GRAY, LINE, size=7.8)
    rounded(ax, 0.68, 0.23, 0.20, 0.13, "折级不确定性与\n结论边界", PALE_GRAY, LINE, size=7.8)
    arrow(ax, (0.255, 0.57), (0.22, 0.36), color=LINE, lw=0.9)
    arrow(ax, (0.575, 0.57), (0.50, 0.36), color=LINE, lw=0.9)
    arrow(ax, (0.895, 0.57), (0.78, 0.36), color=LINE, lw=0.9)
    label(ax, 0.5, 0.10, "从数据可行性出发，以等预算对照和物体级统计约束元学习结论",
          size=8.4, color=MUTED)
    save(fig, "research_route.png")


def adaptation_framework():
    fig, ax = canvas(7.2, 3.75)
    # Lane backgrounds
    ax.add_patch(Rectangle((0.03, 0.55), 0.94, 0.35, facecolor="#FAFBFC", edgecolor="#D8E0E6", linewidth=0.8))
    ax.add_patch(Rectangle((0.03, 0.10), 0.94, 0.34, facecolor="#FAFBFC", edgecolor="#D8E0E6", linewidth=0.8))
    label(ax, 0.055, 0.855, "离线：已知物体", size=8.3, color=BLUE, bold=True, ha="left")
    label(ax, 0.055, 0.395, "在线：未见物体", size=8.3, color=CORAL, bold=True, ha="left")

    top = [
        (0.07, "44通道\n触觉轨迹", PALE_BLUE, BLUE),
        (0.26, "309维\n结构表征", PALE_BLUE, BLUE),
        (0.45, "监督预训练\n稳定编码器", PALE_TEAL, TEAL),
        (0.66, "shot-specific\nReptile", PALE_CORAL, CORAL),
        (0.84, "元初始化\n$\\theta^{(K)}$", PALE_AMBER, AMBER),
    ]
    widths = [0.13, 0.13, 0.15, 0.14, 0.10]
    for i, ((x, text, fill, edge), w) in enumerate(zip(top, widths)):
        rounded(ax, x, 0.65, w, 0.14, text, fill, edge, size=7.7)
        if i < len(top) - 1:
            arrow(ax, (x + w, 0.72), (top[i + 1][0], 0.72))

    bottom = [
        (0.07, 0.13, "K-shot support\nofficial train", PALE_BLUE, BLUE, 0.15),
        (0.30, 0.13, "复制元初始化\n建立5-way头", PALE_AMBER, AMBER, 0.15),
        (0.53, 0.13, "support上\n5步SGD", PALE_CORAL, CORAL, 0.14),
        (0.75, 0.13, "独立query\n准确率评价", PALE_TEAL, TEAL, 0.15),
    ]
    for i, (x, y, text, fill, edge, w) in enumerate(bottom):
        rounded(ax, x, y, w, 0.14, text, fill, edge, size=7.6)
        if i < len(bottom) - 1:
            arrow(ax, (x + w, y + 0.07), (bottom[i + 1][0], y + 0.07))
    arrow(ax, (0.89, 0.65), (0.375, 0.27), color=AMBER, lw=1.2, rad=0.14)
    label(ax, 0.70, 0.47, "每个episode独立复制；适应后参数不跨任务共享", size=7.7, color=MUTED)
    save(fig, "adaptation_framework.png")


def data_funnel():
    fig, ax = canvas(7.2, 3.85)
    levels = [
        (0.06, 0.84, 0.94, "1,120,116 行压力帧", "连续传感记录"),
        (0.10, 0.70, 0.86, "4,314 条完整轨迹", "按episode边界恢复"),
        (0.14, 0.56, 0.78, "4,192 条有效正轨迹", "移除122条negative轨迹"),
        (0.18, 0.42, 0.70, "61 个物体—重量标签", "保留原始标签信息"),
        (0.22, 0.28, 0.62, "33 个物理物体", "归并重量变体；65–255条/物体"),
        (0.26, 0.14, 0.54, "5折未见物体episode", "5-way 1/2/5-shot"),
    ]
    colors = [PALE_BLUE, "#E6F0F7", "#E4F1F4", PALE_TEAL, "#E7F4EC", PALE_AMBER]
    edges = [BLUE, BLUE, TEAL, TEAL, TEAL, AMBER]
    for i, ((x0, ytop, width, main, sub), fill, edge) in enumerate(zip(levels, colors, edges)):
        h = 0.105
        x1 = x0 + width
        next_inset = 0.025 if i < len(levels) - 1 else 0.0
        poly = Polygon(
            [(x0, ytop), (x1, ytop), (x1 - next_inset, ytop - h), (x0 + next_inset, ytop - h)],
            closed=True, facecolor=fill, edgecolor=edge, linewidth=0.9,
        )
        ax.add_patch(poly)
        label(ax, 0.50, ytop - 0.040, main, size=8.5, bold=True, color=NAVY)
        label(ax, 0.50, ytop - 0.078, sub, size=7.1, color=MUTED)
        if i < len(levels) - 1:
            arrow(ax, (0.50, ytop - h - 0.002), (0.50, levels[i + 1][1] + 0.003),
                  color=LINE, lw=0.8)
    label(ax, 0.86, 0.58, "样本单位变化", size=7.5, color=MUTED, bold=True)
    arrow(ax, (0.86, 0.54), (0.86, 0.23), color=LINE, lw=0.9)
    label(ax, 0.885, 0.385, "帧\n→\n轨迹\n→\n物体\n→\nepisode", size=7.0, color=MUTED, ha="left")
    save(fig, "data_audit_funnel.png")


def feature_construction():
    fig, ax = canvas(7.2, 3.55)
    # Schematic trajectory matrix (not empirical data)
    rng = np.random.default_rng(7)
    t = np.linspace(0, 1, 64)
    mat = np.array([
        np.maximum(0, np.sin(np.pi * (t - 0.08 * np.sin(i))) * (0.35 + 0.65 * (i % 7) / 6))
        for i in range(44)
    ])
    mat += 0.035 * rng.standard_normal(mat.shape)
    mat = np.clip(mat, 0, None)
    ax.imshow(mat, extent=(0.055, 0.30, 0.25, 0.78), origin="lower",
              aspect="auto", cmap="Blues", interpolation="nearest", zorder=1)
    ax.add_patch(Rectangle((0.055, 0.25), 0.245, 0.53, fill=False, edgecolor=BLUE, linewidth=1.0))
    label(ax, 0.177, 0.84, "变长压力轨迹 $T\\times44$（示意）", size=8.0, color=BLUE, bold=True)
    label(ax, 0.045, 0.515, "44通道", size=7.2, color=MUTED, rotation=90)
    label(ax, 0.177, 0.205, "交互时间", size=7.2, color=MUTED)

    arrow(ax, (0.31, 0.515), (0.39, 0.515))
    # Statistic chips
    stats = [("均值", BLUE), ("标准差", TEAL), ("最大值", CORAL), ("90%分位", AMBER),
             ("正压力比例", BLUE), ("前半段均值", TEAL), ("后半段均值", CORAL)]
    for i, (name, color) in enumerate(stats):
        row, col = divmod(i, 2)
        x = 0.40 + col * 0.14
        y = 0.70 - row * 0.12
        rounded(ax, x, y, 0.12, 0.075, name, PALE_GRAY, color, size=7.0, lw=0.8, radius=0.008)
    label(ax, 0.47, 0.84, "每个通道分别计算7类统计", size=8.0, color=TEAL, bold=True)
    arrow(ax, (0.66, 0.515), (0.73, 0.515))
    # Vector construction
    for i in range(14):
        ax.add_patch(Rectangle((0.75 + (i % 7) * 0.025, 0.61 - (i // 7) * 0.07),
                               0.019, 0.050, facecolor=PALE_BLUE if i < 7 else PALE_TEAL,
                               edgecolor=LINE, linewidth=0.45))
    label(ax, 0.835, 0.73, "44 × 7 = 308维", size=7.6, color=NAVY, bold=True)
    rounded(ax, 0.74, 0.30, 0.19, 0.10, "加入对数轨迹长度", PALE_AMBER, AMBER, size=7.2)
    arrow(ax, (0.835, 0.50), (0.835, 0.40), color=LINE, lw=0.9)
    rounded(ax, 0.76, 0.12, 0.15, 0.10, "最终309维\n结构表征", PALE_CORAL, CORAL, size=7.5)
    arrow(ax, (0.835, 0.30), (0.835, 0.22), color=LINE, lw=0.9)
    label(ax, 0.47, 0.16, "保持通道身份；仅在空间消融中进行全通道平均", size=7.6, color=MUTED)
    save(fig, "feature_construction.png")


def object_folds():
    fig, ax = canvas(7.2, 3.65)
    x0, y0 = 0.20, 0.16
    cw, ch = 0.135, 0.125
    # Headers
    for c in range(5):
        label(ax, x0 + (c + 0.5) * cw, 0.86, f"物体折{c + 1}", size=7.8, color=NAVY, bold=True)
        label(ax, x0 + (c + 0.5) * cw, 0.815, f"{[7,7,7,6,6][c]}个物体", size=6.8, color=MUTED)
    for r in range(5):
        label(ax, 0.11, y0 + (4 - r + 0.5) * ch, f"第{r + 1}轮", size=7.8, color=NAVY, bold=True)
        for c in range(5):
            y = y0 + (4 - r) * ch
            test = r == c
            fill = PALE_CORAL if test else PALE_BLUE
            edge = CORAL if test else BLUE
            text = "元测试\n仅support可见" if test else "监督预训练\n+元训练"
            rounded(ax, x0 + c * cw + 0.005, y + 0.007, cw - 0.010, ch - 0.014,
                    text, fill, edge, size=6.35, lw=0.75, radius=0.006)
    # Legend
    ax.add_patch(Rectangle((0.23, 0.055), 0.025, 0.025, facecolor=PALE_BLUE, edgecolor=BLUE, linewidth=0.7))
    label(ax, 0.265, 0.067, "训练物体", size=7.0, color=MUTED, ha="left")
    ax.add_patch(Rectangle((0.43, 0.055), 0.025, 0.025, facecolor=PALE_CORAL, edgecolor=CORAL, linewidth=0.7))
    label(ax, 0.465, 0.067, "当前未见物体", size=7.0, color=MUTED, ha="left")
    label(ax, 0.72, 0.067, "每个物体恰好测试一次", size=7.0, color=MUTED)
    save(fig, "object_folds.png")


def episode_construction():
    fig, ax = canvas(7.2, 4.0)
    left, support_x, query_x = 0.05, 0.23, 0.60
    y_top, row_gap = 0.76, 0.125
    label(ax, 0.345, 0.88, "support：official train", size=8.3, color=BLUE, bold=True)
    label(ax, 0.725, 0.88, "query：official test", size=8.3, color=CORAL, bold=True)
    label(ax, 0.345, 0.83, "每类K=1/2/5条完整轨迹", size=6.9, color=MUTED)
    label(ax, 0.725, 0.83, "每类固定5条完整轨迹", size=6.9, color=MUTED)
    for r in range(5):
        y = y_top - r * row_gap
        rounded(ax, left, y - 0.035, 0.11, 0.07, f"物体{r + 1}", PALE_GRAY, LINE, size=7.2, lw=0.7)
        for c in range(5):
            alpha_fill = [BLUE, "#6F9CC2", "#8BB0CF", "#A7C3DD", "#C3D7E8"][c]
            ax.add_patch(Rectangle((support_x + c * 0.052, y - 0.027), 0.035, 0.054,
                                   facecolor=alpha_fill, edgecolor=BLUE, linewidth=0.55))
            label(ax, support_x + c * 0.052 + 0.0175, y, str(c + 1), size=5.8, color=PAPER, bold=True)
        for c in range(5):
            ax.add_patch(Rectangle((query_x + c * 0.052, y - 0.027), 0.035, 0.054,
                                   facecolor="#F09A86", edgecolor=CORAL, linewidth=0.55))
    # Nested-shot guide
    yb = 0.095
    ax.plot([support_x, support_x + 0.035], [yb, yb], color=BLUE, lw=2.2)
    label(ax, support_x + 0.017, yb - 0.037, "1-shot", size=6.4, color=BLUE)
    ax.plot([support_x, support_x + 0.087], [yb + 0.045, yb + 0.045], color=BLUE, lw=2.2)
    label(ax, support_x + 0.044, yb + 0.008, "2-shot", size=6.4, color=BLUE)
    ax.plot([support_x, support_x + 0.243], [yb + 0.09, yb + 0.09], color=BLUE, lw=2.2)
    label(ax, support_x + 0.122, yb + 0.053, "5-shot", size=6.4, color=BLUE)
    # Adaptation block
    rounded(ax, 0.89, 0.57, 0.085, 0.14, "复制对应shot\n元初始化", PALE_AMBER, AMBER, size=6.8)
    rounded(ax, 0.89, 0.35, 0.085, 0.14, "support上\n5步SGD", PALE_CORAL, CORAL, size=6.8)
    rounded(ax, 0.89, 0.13, 0.085, 0.14, "25条query\n计算准确率", PALE_TEAL, TEAL, size=6.8)
    arrow(ax, (0.86, 0.64), (0.89, 0.64), color=BLUE, lw=0.9)
    arrow(ax, (0.932, 0.57), (0.932, 0.49), color=LINE, lw=0.9)
    arrow(ax, (0.86, 0.42), (0.89, 0.42), color=CORAL, lw=0.9)
    arrow(ax, (0.932, 0.35), (0.932, 0.27), color=LINE, lw=0.9)
    label(ax, 0.50, 0.025, "每个方格代表一条完整机器人交互轨迹，而不是单帧压力数据", size=7.0, color=MUTED)
    save(fig, "episode_construction.png")


if __name__ == "__main__":
    research_route()
    adaptation_framework()
    data_funnel()
    feature_construction()
    object_folds()
    episode_construction()
