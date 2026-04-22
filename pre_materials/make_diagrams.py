"""Generate framework diagrams for the UAV-UGV cooperative navigation presentation.

Produces PNGs under /workspace/pre_materials/diagrams/*.
Style goal: modern, clean, flat-design academic presentation diagrams.
"""
from __future__ import annotations

import os
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon, Wedge
from matplotlib.path import Path
import numpy as np

mpl.rcParams["font.sans-serif"] = [
    "Noto Sans CJK SC",
    "Noto Sans CJK JP",
    "WenQuanYi Micro Hei",
    "Droid Sans Fallback",
    "DejaVu Sans",
]
mpl.rcParams["axes.unicode_minus"] = False

OUT = "/workspace/pre_materials/diagrams"
os.makedirs(OUT, exist_ok=True)

# Palette – modern flat
C_BG = "#FFFFFF"
C_INK = "#1F2937"         # dark slate
C_MUTED = "#6B7280"
C_PRIMARY = "#2563EB"     # blue
C_PRIMARY_SOFT = "#DBEAFE"
C_SECONDARY = "#10B981"   # green
C_SECONDARY_SOFT = "#D1FAE5"
C_ACCENT = "#F59E0B"      # amber
C_ACCENT_SOFT = "#FEF3C7"
C_DANGER = "#EF4444"
C_DANGER_SOFT = "#FEE2E2"
C_PURPLE = "#8B5CF6"
C_PURPLE_SOFT = "#EDE9FE"
C_GRID = "#E5E7EB"


def fancy_box(ax, xy, w, h, *, fc="#FFFFFF", ec=C_INK, lw=1.6, rounding=0.02):
    x, y = xy
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.02,rounding_size={rounding}",
        linewidth=lw, edgecolor=ec, facecolor=fc,
    )
    ax.add_patch(box)
    return box


def arrow(ax, a, b, *, color=C_INK, lw=2.0, style="->", rad=0.0, ls="-"):
    ar = FancyArrowPatch(
        a, b,
        arrowstyle=style,
        mutation_scale=18,
        color=color,
        lw=lw,
        linestyle=ls,
        connectionstyle=f"arc3,rad={rad}",
        zorder=5,
    )
    ax.add_patch(ar)
    return ar


def text(ax, xy, s, *, size=11, color=C_INK, weight="normal", ha="center", va="center"):
    ax.text(xy[0], xy[1], s, fontsize=size, color=color, ha=ha, va=va,
            fontweight=weight, zorder=6)


def save(fig, name, dpi=220):
    p = os.path.join(OUT, name)
    fig.savefig(p, dpi=dpi, bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)
    print("saved", p)


def new_ax(w=14, h=8):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_subplot(111)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


# -----------------------------------------------------------------------------
# 1) Overall framework diagram
# -----------------------------------------------------------------------------
def diagram_overall_framework():
    fig, ax = new_ax(16, 9)
    text(ax, (8, 8.55), "非对称 DMPC–CBF 空地协同规划总体框架",
         size=22, weight="bold", color=C_INK)
    text(ax, (8, 8.1), "Asymmetric DMPC with Control Barrier Functions for UAV–UGV Cooperation",
         size=12, color=C_MUTED)

    # Layer backgrounds
    layers = [
        (0.4, 6.1, 15.2, 1.5, "感知与环境建模  Environment & Perception", C_PRIMARY_SOFT, C_PRIMARY),
        (0.4, 3.9, 15.2, 2.0, "非对称 DMPC 规划层  Asymmetric DMPC Planning", C_SECONDARY_SOFT, C_SECONDARY),
        (0.4, 1.9, 15.2, 1.8, "事件触发兜底机制  Event-Triggered Fallback", C_ACCENT_SOFT, C_ACCENT),
        (0.4, 0.2, 15.2, 1.5, "执行与闭环控制  Actuation & Closed-loop", C_PURPLE_SOFT, C_PURPLE),
    ]
    for x, y, w, h, title, fc, ec in layers:
        fancy_box(ax, (x, y), w, h, fc=fc, ec=ec, lw=1.2, rounding=0.06)
        text(ax, (x + 0.2, y + h - 0.25), title, size=12, weight="bold",
             color=ec, ha="left")

    # Perception layer blocks
    perc_blocks = [
        (0.9, 6.25, 3.4, 0.9, "2D 栅格地图\nOccupancy Map"),
        (4.6, 6.25, 3.4, 0.9, "ESDF / EDT 连续距离场\nEuclidean Distance Field"),
        (8.3, 6.25, 3.4, 0.9, "RSSI 路径损耗模型\nP_0 − 10α log_1_0d"),
        (12.0, 6.25, 3.2, 0.9, "稀疏全局航点\nGlobal Waypoints"),
    ]
    for x, y, w, h, s in perc_blocks:
        fancy_box(ax, (x, y), w, h, fc="#FFFFFF", ec=C_PRIMARY, lw=1.6)
        text(ax, (x + w / 2, y + h / 2), s, size=10, color=C_INK)

    # DMPC layer – Leader / Follower
    fancy_box(ax, (0.9, 4.05), 6.8, 1.6, fc="#FFFFFF", ec=C_SECONDARY, lw=1.8)
    text(ax, (4.3, 5.45), "UGV (Leader) 局部优化", size=12, weight="bold", color=C_SECONDARY)
    text(ax, (4.3, 5.05), "min  Σ ‖x_L − x_goal‖²_{Q_L} + ‖u_L‖²_{R_L}", size=10)
    text(ax, (4.3, 4.72), "s.t.  室内 DCBF 硬约束  h_obs  ≥ 0", size=10)
    text(ax, (4.3, 4.42), "        动态速度上限  v_max^{L,curr}", size=10)
    text(ax, (4.3, 4.15), "输出：预测轨迹  x_L^{pred}", size=10, color=C_MUTED, weight="bold")

    fancy_box(ax, (8.3, 4.05), 6.9, 1.6, fc="#FFFFFF", ec=C_SECONDARY, lw=1.8)
    text(ax, (11.75, 5.45), "UAV (Follower) 局部优化", size=12, weight="bold", color=C_SECONDARY)
    text(ax, (11.75, 5.05), "min  Σ ‖e_F‖²_{Q_F} + ‖u_F‖²_{R_F} + λ ε", size=10)
    text(ax, (11.75, 4.72), "s.t.  室外墙体 DCBF 硬约束  h_wall  ≥ 0", size=10)
    text(ax, (11.75, 4.42), "        通信软约束  h_comm ≥ −ε ,  ε ≥ 0", size=10)
    text(ax, (11.75, 4.15), "输出：ε*(k|t) 及控制 u_F", size=10, color=C_MUTED, weight="bold")

    # Leader -> Follower broadcast
    arrow(ax, (7.7, 4.85), (8.3, 4.85), color=C_SECONDARY, lw=2.2)
    text(ax, (8.0, 5.05), "x_L^{pred}", size=9, color=C_SECONDARY, weight="bold")

    # Fallback layer
    fancy_box(ax, (0.9, 2.05), 6.5, 1.55, fc="#FFFFFF", ec=C_ACCENT, lw=1.6)
    text(ax, (4.15, 3.35), "松弛变量监测  ε*_max(t) = max_k ε*(k|t)",
         size=11, weight="bold", color=C_ACCENT)
    text(ax, (4.15, 2.95), "判定条件：ε*_max(t) > ε_th  ⇒  UAV 被墙角卡住",
         size=10)
    text(ax, (4.15, 2.55), "物理受困信号 ⇒  自适应反馈至 UGV 速度上限",
         size=10)
    text(ax, (4.15, 2.25), "v_max^{L,next} = v_base · exp(−κ · max(0, ε*_max − ε_th))",
         size=10, color=C_DANGER, weight="bold")

    fancy_box(ax, (8.0, 2.05), 7.2, 1.55, fc="#FFFFFF", ec=C_ACCENT, lw=1.6)
    text(ax, (11.6, 3.35), "动态事件触发兜底机制的作用",
         size=11, weight="bold", color=C_ACCENT)
    text(ax, (11.6, 2.95), "• 指数衰减律压制 UGV 速度，强制减速 / 悬停等待",
         size=10, ha="center")
    text(ax, (11.6, 2.65), "• 100% 通信维持：RSSI ≥ RSSI_th",
         size=10, ha="center")
    text(ax, (11.6, 2.35), "• 彻底化解 Pulling Paradox（拉扯死锁）",
         size=10, ha="center")

    # Fallback arrow: UAV -> UGV speed cap
    arrow(ax, (11.75, 4.05), (11.75, 3.7), color=C_DANGER, lw=2.2, rad=0.0)
    arrow(ax, (8.0, 2.82), (7.4, 2.82), color=C_DANGER, lw=2.2, ls="--")
    arrow(ax, (2.5, 3.6), (2.5, 4.05), color=C_DANGER, lw=2.2)
    text(ax, (2.8, 3.82), "反馈", size=9, color=C_DANGER, weight="bold", ha="left")

    # Actuation layer
    act_blocks = [
        (0.9, 0.35, 4.4, 1.15, "UGV 底层控制\n单积分器  x_{k+1} = x_k + u_k Δt"),
        (5.6, 0.35, 4.6, 1.15, "UAV 底层控制\n追踪 x_L^{pred} + 墙体避障"),
        (10.5, 0.35, 4.7, 1.15, "闭环反馈\n状态回传 ⇒  下一轮 DMPC 求解"),
    ]
    for x, y, w, h, s in act_blocks:
        fancy_box(ax, (x, y), w, h, fc="#FFFFFF", ec=C_PURPLE, lw=1.6)
        text(ax, (x + w / 2, y + h / 2), s, size=10, color=C_INK)

    # connecting arrows between layers
    for x in (2.5, 7.5, 12.0):
        arrow(ax, (x, 6.1), (x, 5.65), color=C_MUTED, lw=1.4)
    for x in (4.3, 11.75):
        arrow(ax, (x, 4.05), (x, 3.6), color=C_MUTED, lw=1.4)
    for x in (4.15, 11.6):
        arrow(ax, (x, 2.05), (x, 1.5), color=C_MUTED, lw=1.4)

    save(fig, "01_overall_framework.png")


# -----------------------------------------------------------------------------
# 2) Three-stage mission strategy
# -----------------------------------------------------------------------------
def diagram_three_stage():
    fig, ax = new_ax(15, 7)
    text(ax, (7.5, 6.5), "三阶段任务策略  Three-Stage Mission Strategy",
         size=20, weight="bold")

    # Timeline spine
    ax.plot([1, 14], [3.5, 3.5], color=C_GRID, lw=2, zorder=1)

    stages = [
        (2.5, 3.5, C_PRIMARY, "阶段 1  部署 Deploy",
         "UAV 飞向最佳中继切入点 x_A\nRSSI(x_A, x_L^start) ≥ RSSI_th"),
        (7.5, 3.5, C_SECONDARY, "阶段 2  协同中继 Cooperate",
         "激活非对称 DMPC 框架\nUGV 室内探索 + UAV 室外伴飞 + 软/硬 CBF"),
        (12.5, 3.5, C_ACCENT, "阶段 3  返航 RTL",
         "UGV 抵达终点\nUAV 自当前点 B 触发 Return-to-Launch"),
    ]
    for cx, cy, c, title, body in stages:
        Circle_ = Circle((cx, cy), 0.42, facecolor=c, edgecolor="white", lw=3, zorder=3)
        ax.add_patch(Circle_)
        text(ax, (cx, cy), title.split("  ")[0].split(" ")[1], size=12,
             weight="bold", color="white")
        fancy_box(ax, (cx - 2.2, cy + 0.9), 4.4, 1.6, fc="#FFFFFF", ec=c, lw=1.6)
        text(ax, (cx, cy + 2.15), title, size=11, weight="bold", color=c)
        text(ax, (cx, cy + 1.45), body, size=10)

    # Environment visualization at bottom
    fancy_box(ax, (0.6, 0.3), 13.8, 2.4, fc="#F9FAFB", ec=C_GRID, lw=1.2)
    text(ax, (7.5, 2.45), "场景示意：UGV 室内走廊（Leader）  +  UAV 室外伴飞（Follower）",
         size=10, color=C_MUTED, weight="bold")
    # Building
    ax.add_patch(Rectangle((2.6, 0.7), 9.8, 1.4, facecolor="#EEF2FF",
                           edgecolor=C_PRIMARY, lw=1.4))
    for xx in np.linspace(3.2, 11.8, 7):
        ax.add_patch(Rectangle((xx - 0.18, 1.1), 0.36, 0.6,
                               facecolor="#BFDBFE", edgecolor=C_PRIMARY, lw=0.8))
    text(ax, (7.5, 0.55), "Building / Corridor", size=9, color=C_PRIMARY, weight="bold")
    # UGV
    ax.add_patch(Rectangle((4.3, 1.3), 0.5, 0.3, facecolor=C_PRIMARY, ec="white"))
    ax.add_patch(Circle((4.4, 1.3), 0.08, facecolor="black"))
    ax.add_patch(Circle((4.7, 1.3), 0.08, facecolor="black"))
    text(ax, (4.55, 1.9), "UGV", size=8, color=C_PRIMARY, weight="bold")
    # UAV
    ax.add_patch(Polygon([(8.2, 2.1), (8.45, 2.3), (8.7, 2.1), (8.45, 2.25)],
                          facecolor=C_SECONDARY, ec="white"))
    ax.add_patch(Circle((8.45, 2.25), 0.04, facecolor="black"))
    text(ax, (8.45, 2.4), "UAV", size=8, color=C_SECONDARY, weight="bold")
    # RSSI wave
    for r in (0.25, 0.5, 0.75):
        ax.add_patch(Wedge((4.55, 1.6), r, 30, 150, width=0.02,
                            facecolor="none", edgecolor=C_DANGER, lw=1))

    save(fig, "02_three_stage.png")


# -----------------------------------------------------------------------------
# 3) Asymmetric DMPC leader-follower flow
# -----------------------------------------------------------------------------
def diagram_asym_dmpc():
    fig, ax = new_ax(15, 8)
    text(ax, (7.5, 7.5), "非对称 DMPC 主从架构  Asymmetric Leader–Follower DMPC",
         size=20, weight="bold")
    text(ax, (7.5, 7.05), "时序解耦 + 单向广播  ⇒  求解复杂度从 O(2n) 降至 2·O(n)",
         size=11, color=C_MUTED)

    # Leader card
    fancy_box(ax, (0.6, 2.6), 6.4, 3.8, fc="#FFFFFF", ec=C_PRIMARY, lw=2.0, rounding=0.05)
    fancy_box(ax, (0.6, 5.9), 6.4, 0.5, fc=C_PRIMARY, ec=C_PRIMARY)
    text(ax, (3.8, 6.15), "UGV  Leader  (室内探索)", size=13, weight="bold", color="white")
    text(ax, (3.8, 5.55), "Cost:  ‖x_L − x_goal‖²_{Q_L} + ‖u_L‖²_{R_L}", size=11)
    text(ax, (3.8, 5.15), "s.t.  单积分器运动学", size=10, color=C_MUTED)
    text(ax, (3.8, 4.8), "室内障碍 DCBF 硬约束", size=10, color=C_INK, weight="bold")
    text(ax, (3.8, 4.5), "Δh_obs + γ_0 h_obs ≥ 0", size=10)
    text(ax, (3.8, 4.05), "动态速度上限：  ‖u_L‖ ≤ v_max^{L, curr}", size=10,
         color=C_DANGER, weight="bold")
    text(ax, (3.8, 3.55), "求解器：IPOPT / CasADi", size=10, color=C_MUTED)
    text(ax, (3.8, 3.1), "输出：预测轨迹 x_L^{pred}", size=11, weight="bold", color=C_PRIMARY)

    # Follower card
    fancy_box(ax, (8.0, 2.6), 6.4, 3.8, fc="#FFFFFF", ec=C_SECONDARY, lw=2.0, rounding=0.05)
    fancy_box(ax, (8.0, 5.9), 6.4, 0.5, fc=C_SECONDARY, ec=C_SECONDARY)
    text(ax, (11.2, 6.15), "UAV  Follower  (室外伴飞)", size=13, weight="bold", color="white")
    text(ax, (11.2, 5.55), "Cost:  ‖e_F‖²_{Q_F} + ‖u_F‖²_{R_F} + λ ε", size=11)
    text(ax, (11.2, 5.15), "追踪误差 e_F = x_F − x_L^{pred}", size=10, color=C_MUTED)
    text(ax, (11.2, 4.8), "室外墙体 DCBF 硬约束", size=10, color=C_INK, weight="bold")
    text(ax, (11.2, 4.5), "Δh_wall + γ_1 h_wall ≥ 0", size=10)
    text(ax, (11.2, 4.1), "通信 DCBF 软约束 (松弛变量 ε)", size=10,
         color=C_DANGER, weight="bold")
    text(ax, (11.2, 3.8), "Δh_comm + γ_2 h_comm ≥ − ε , ε ≥ 0", size=10)
    text(ax, (11.2, 3.35), "精确罚函数 λ · ε  保证可行性", size=10, color=C_MUTED)
    text(ax, (11.2, 2.9), "输出：u_F , ε*(k|t)", size=11, weight="bold", color=C_SECONDARY)

    # Broadcast arrow
    arrow(ax, (7.0, 4.5), (8.0, 4.5), color=C_PRIMARY, lw=3, rad=0.0)
    text(ax, (7.5, 4.75), "广播  x_L^{pred}", size=11, color=C_PRIMARY, weight="bold")
    text(ax, (7.5, 4.25), "(单向耦合)", size=9, color=C_MUTED)

    # Fallback feedback arrow (bottom)
    fancy_box(ax, (3.2, 0.9), 8.6, 1.2, fc=C_ACCENT_SOFT, ec=C_ACCENT, lw=1.8)
    text(ax, (7.5, 1.75), "动态事件触发兜底机制", size=12, weight="bold", color=C_ACCENT)
    text(ax, (7.5, 1.25), "v_max^{L,next} = v_base · exp(−κ · max(0, ε*_max(t) − ε_th))",
         size=11)

    arrow(ax, (11.2, 2.6), (7.5, 2.1), color=C_ACCENT, lw=2.2, rad=-0.2)
    text(ax, (10.5, 2.4), "ε*_max(t)", size=10, color=C_ACCENT, weight="bold")
    arrow(ax, (3.8, 2.1), (3.8, 2.6), color=C_DANGER, lw=2.2)
    text(ax, (4.2, 2.35), "更新速度上限", size=9, color=C_DANGER, weight="bold", ha="left")

    save(fig, "03_asymmetric_dmpc.png")


# -----------------------------------------------------------------------------
# 4) Fallback closed-loop (timing diagram)
# -----------------------------------------------------------------------------
def diagram_fallback_loop():
    fig, ax = new_ax(15, 8)
    text(ax, (7.5, 7.5), "事件触发兜底控制闭环  Event-Triggered Fallback Closed Loop",
         size=20, weight="bold")

    # Cycle nodes arranged in a loop
    nodes = [
        (2.5, 5.2, "1  UGV 求解", "x_L^{pred} , u_L*", C_PRIMARY),
        (7.5, 6.0, "2  广播轨迹", "Leader → Follower", C_MUTED),
        (12.5, 5.2, "3  UAV 求解", "u_F* , ε*(k|t)", C_SECONDARY),
        (12.5, 2.2, "4  检测 ε*_max(t)", "与阈值 ε_th 比较", C_ACCENT),
        (7.5, 1.4, "5  计算 v_max^{L,next}", "v_base·exp(−κΔε)", C_DANGER),
        (2.5, 2.2, "6  下一周期\n更新 UGV 速度上限", "v_max^{L,curr}", C_INK),
    ]
    for x, y, title, sub, c in nodes:
        fancy_box(ax, (x - 1.5, y - 0.6), 3.0, 1.2, fc="#FFFFFF", ec=c, lw=1.8)
        text(ax, (x, y + 0.22), title, size=11, weight="bold", color=c)
        text(ax, (x, y - 0.2), sub, size=10)

    seq = [(2.5, 5.2), (7.5, 6.0), (12.5, 5.2), (12.5, 2.2),
           (7.5, 1.4), (2.5, 2.2), (2.5, 5.2)]
    for (a, b) in zip(seq, seq[1:]):
        arrow(ax, a, b, color=C_MUTED, lw=2.0, rad=0.12)

    # Graph of epsilon vs. time on the right
    fancy_box(ax, (0.5, 0.2), 14, 0.7, fc="#F9FAFB", ec=C_GRID, lw=1.0)
    text(ax, (7.5, 0.55),
         "周期 Δt = 0.12 s    预测时域 N = 12    λ = 10⁴    CasADi + IPOPT",
         size=10, color=C_MUTED, weight="bold")

    save(fig, "04_fallback_loop.png")


# -----------------------------------------------------------------------------
# 5) RSSI -> distance -> CBF conversion diagram
# -----------------------------------------------------------------------------
def diagram_rssi_to_cbf():
    fig = plt.figure(figsize=(15, 7))
    gs = fig.add_gridspec(1, 3, wspace=0.25, left=0.04, right=0.98, top=0.86, bottom=0.1)
    fig.suptitle("通信约束建模：RSSI → 距离 → CBF 软约束",
                 fontsize=18, fontweight="bold", color=C_INK, y=0.96)

    # (1) RSSI vs distance
    ax1 = fig.add_subplot(gs[0, 0])
    d = np.linspace(1, 300, 400)
    P0, alpha = -30, 2.5
    rssi = P0 - 10 * alpha * np.log10(d)
    ax1.plot(d, rssi, color=C_PRIMARY, lw=2.2)
    rssi_th = -90
    dmax = 10 ** ((P0 - rssi_th) / (10 * alpha))
    ax1.axhline(rssi_th, color=C_DANGER, ls="--", lw=1.5)
    ax1.axvline(dmax, color=C_SECONDARY, ls="--", lw=1.5)
    ax1.fill_between(d, rssi, rssi_th, where=(rssi >= rssi_th),
                     color=C_SECONDARY_SOFT, alpha=0.6)
    ax1.set_title("① 对数路径损耗模型\nRSSI = P_0 − 10α log_1_0(d)",
                  fontsize=12, fontweight="bold")
    ax1.set_xlabel("距离 d = ‖x_F − x_L‖_2")
    ax1.set_ylabel("RSSI  (dBm)")
    ax1.text(dmax + 8, rssi_th + 1, "RSSI_th", color=C_DANGER, fontsize=10)
    ax1.text(dmax + 2, -120, "d_max", color=C_SECONDARY, fontsize=10, weight="bold")
    ax1.grid(alpha=0.3)

    # (2) Feasible region circle
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_aspect("equal")
    ax2.set_xlim(-5, 5)
    ax2.set_ylim(-5, 5)
    ax2.add_patch(Circle((0, 0), 4.0, facecolor=C_SECONDARY_SOFT,
                         edgecolor=C_SECONDARY, lw=2))
    ax2.add_patch(Circle((0, 0), 0.2, facecolor=C_PRIMARY))
    ax2.text(0, -0.6, "UGV (x_L)", ha="center", fontsize=10,
             color=C_PRIMARY, weight="bold")
    ax2.add_patch(Polygon([(2.5, 2.3), (2.9, 2.7), (3.3, 2.3), (2.9, 2.5)],
                           facecolor=C_ACCENT, ec="white"))
    ax2.text(2.9, 3.0, "UAV (x_F)", ha="center", fontsize=10,
             color=C_ACCENT, weight="bold")
    ax2.annotate("", xy=(2.9, 2.4), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="->", color=C_DANGER, lw=1.8))
    ax2.text(1.2, 1.0, "d_max", color=C_DANGER, fontsize=11, weight="bold")
    ax2.set_title("② 等价距离约束\nd_max = 10^{(P_0−RSSI_th)/(10α)}",
                  fontsize=12, fontweight="bold")
    ax2.grid(alpha=0.3)

    # (3) CBF formulation
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis("off")
    ax3.set_xlim(0, 1)
    ax3.set_ylim(0, 1)
    ax3.set_title("③ DCBF 软约束 + 精确罚函数",
                  fontsize=12, fontweight="bold")
    lines = [
        ("硬障碍（墙体/室内）",      "Δh_obs + γ_0 h_obs ≥ 0",      C_PRIMARY),
        ("",                           "Δh_wall + γ_1 h_wall ≥ 0",    C_PRIMARY),
        ("通信（软约束）",             "h_comm(Δx) = d_max² − ‖Δx‖²", C_SECONDARY),
        ("",                           "Δh_comm + γ_2 h_comm ≥ −ε",   C_SECONDARY),
        ("精确罚函数 (L_1)",            "min …  + λ · ε  ,  ε ≥ 0",   C_DANGER),
    ]
    y0 = 0.88
    for i, (lbl, eq, col) in enumerate(lines):
        y = y0 - i * 0.18
        if lbl:
            ax3.text(0.02, y + 0.05, lbl, fontsize=10, color=C_MUTED)
        ax3.text(0.04, y, eq, fontsize=12, color=col, weight="bold")

    ax3.text(0.02, 0.02,
             "λ = 10⁴  保证在极端墙角拓扑下 100% Feasibility",
             fontsize=9, color=C_ACCENT, weight="bold", style="italic")

    save(fig, "05_rssi_cbf.png")


# -----------------------------------------------------------------------------
# 6) Pulling-paradox illustration (before / after)
# -----------------------------------------------------------------------------
def diagram_pulling_paradox():
    fig, axes = plt.subplots(1, 2, figsize=(15, 6.5))
    fig.suptitle("拉扯悖论的破解  Breaking the Pulling Paradox",
                 fontsize=18, fontweight="bold", y=0.98)

    scenarios = [
        ("基线 Hard-CBF：可行集为空 ⇒ Infeasible",
         C_DANGER, False),
        ("Ours 软约束 + 兜底：UGV 减速等待 ⇒ 协同恢复",
         C_SECONDARY, True),
    ]

    for ax, (title, color, fixed) in zip(axes, scenarios):
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 8)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title, fontsize=12, fontweight="bold", color=color, pad=10)

        # Building + U-shape trap
        ax.add_patch(Rectangle((1, 2), 10, 3.3, facecolor="#EEF2FF",
                                edgecolor=C_PRIMARY, lw=1.4))
        ax.add_patch(Rectangle((5.5, 5.3), 3.0, 1.6, facecolor="#FEE2E2",
                                edgecolor=C_DANGER, lw=1.4))
        ax.add_patch(Rectangle((5.5, 5.3), 0.5, 1.6, facecolor="#DC2626"))
        ax.add_patch(Rectangle((8.0, 5.3), 0.5, 1.6, facecolor="#DC2626"))
        ax.text(7.0, 6.15, "U-shape 障碍", ha="center", fontsize=10,
                color=C_DANGER, weight="bold")
        ax.text(6.0, 3.65, "Corridor (UGV path)", ha="center",
                fontsize=10, color=C_PRIMARY)

        # UGV path
        xgv = np.linspace(1.5, 10.5, 40)
        ygv = np.full_like(xgv, 3.5)
        ax.plot(xgv, ygv, color=C_PRIMARY, lw=2.5, ls="--", alpha=0.7)
        # UAV path
        if fixed:
            # go around
            t = np.linspace(0, 1, 100)
            xuav = 1.5 + 9.0 * t
            yuav = np.where(t < 0.5,
                            3.5 + 3.0 * t * 2,
                            5.5 + 2.0 * np.sin((t - 0.5) * np.pi))
            yuav = np.clip(yuav, 3.5, 7.7)
            # path: go up, detour around the trap, come back
            xuav = [1.5, 3.0, 5.0, 5.5, 5.0, 5.0, 6.0, 7.0, 8.0, 9.0, 9.0, 9.5, 10.5]
            yuav = [6.5, 6.8, 6.9, 7.4, 7.5, 7.5, 7.5, 7.5, 7.5, 7.5, 7.0, 6.8, 6.5]
            ax.plot(xuav, yuav, color=C_SECONDARY, lw=2.5)
            # current UGV position – stopped at x=5
            ax.add_patch(Rectangle((4.7, 3.35), 0.6, 0.35,
                                    facecolor=C_PRIMARY, ec="white"))
            ax.text(5.0, 3.0, "UGV 悬停等待", ha="center", fontsize=9,
                    color=C_PRIMARY, weight="bold")
            # UAV going around
            ax.add_patch(Polygon([(7.3, 7.4), (7.6, 7.65), (7.9, 7.4), (7.6, 7.55)],
                                  facecolor=C_SECONDARY, ec="white"))
            # Comm link
            ax.plot([5.0, 7.6], [3.5, 7.4], color=C_ACCENT, lw=1.5, ls=":")
            ax.text(6.3, 5.6, "Link OK", color=C_ACCENT,
                    fontsize=9, weight="bold", rotation=55)
        else:
            xuav = [1.5, 3.0, 5.0, 5.2]
            yuav = [6.5, 6.8, 6.9, 6.5]
            ax.plot(xuav, yuav, color=C_SECONDARY, lw=2.5)
            ax.add_patch(Polygon([(4.95, 6.4), (5.2, 6.65), (5.45, 6.4), (5.2, 6.55)],
                                  facecolor=C_SECONDARY, ec="white"))
            ax.text(5.2, 6.05, "被墙角卡住!", ha="center", fontsize=9,
                    color=C_DANGER, weight="bold")
            # UGV keeps pushing
            ax.add_patch(Rectangle((8.7, 3.35), 0.6, 0.35,
                                    facecolor=C_PRIMARY, ec="white"))
            ax.text(9.0, 3.0, "UGV 继续前进", ha="center", fontsize=9,
                    color=C_PRIMARY, weight="bold")
            # Broken comm
            ax.plot([9.0, 5.2], [3.5, 6.5], color=C_DANGER, lw=1.5, ls=":")
            ax.text(7.0, 4.9, "Link Lost", color=C_DANGER,
                    fontsize=10, weight="bold", rotation=35)

    plt.tight_layout()
    save(fig, "06_pulling_paradox.png")


# -----------------------------------------------------------------------------
# 7) Contribution visual bullets
# -----------------------------------------------------------------------------
def diagram_contributions():
    fig, ax = new_ax(14, 7.5)
    text(ax, (7, 7.0), "本文三大核心贡献  Key Contributions",
         size=20, weight="bold")

    items = [
        (2.5, 4.0, C_PRIMARY,  "①",
         "非对称 DMPC 架构",
         "Leader-Follower 时序解耦\n单步求解 ~10 ms"),
        (7.0, 4.0, C_SECONDARY, "②",
         "软/硬 CBF 混合安全滤波",
         "障碍硬约束 + 通信软约束\n100% 求解可行性"),
        (11.5, 4.0, C_ACCENT,  "③",
         "动态事件触发兜底",
         "监测 ε 峰值 ⇒ 压制 UGV 速度\n彻底化解 Pulling Paradox"),
    ]
    for cx, cy, c, tag, title, body in items:
        ax.add_patch(Circle((cx, cy + 1.1), 0.6, facecolor=c, ec="white", lw=3))
        text(ax, (cx, cy + 1.1), tag, size=22, weight="bold", color="white")
        fancy_box(ax, (cx - 1.8, cy - 1.5), 3.6, 2.2, fc="#FFFFFF", ec=c, lw=1.8)
        text(ax, (cx, cy + 0.1), title, size=13, weight="bold", color=c)
        text(ax, (cx, cy - 0.6), body, size=10.5, color=C_INK)

    fancy_box(ax, (1, 0.4), 12, 1.0, fc="#F9FAFB", ec=C_GRID, lw=1.0)
    text(ax, (7, 1.1),
         "核心创新：首次把 UAV 松弛变量作为 “物理受困信号” ，形成自下而上的数学求解 ↔ 物理协同闭环反馈",
         size=11, color=C_INK, weight="bold")
    text(ax, (7, 0.65),
         "实验验证：L 型拐角 + U 型陷阱 均稳定可解，100% 通信维持、0% 碰撞",
         size=10, color=C_MUTED)
    save(fig, "07_contributions.png")


# -----------------------------------------------------------------------------
# 8) Experiment metric comparison bar chart
# -----------------------------------------------------------------------------
def diagram_metrics():
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.2))
    fig.suptitle("定量对比  Quantitative Comparison  (3 scenarios × 3 methods)",
                 fontsize=16, fontweight="bold", y=1.02)

    methods = ["Ours (Soft-CBF)", "Hard-CBF", "CMPC"]
    colors = [C_SECONDARY, C_DANGER, C_ACCENT]

    scenarios = [
        ("L-Corner / Basic",
         {"Feasibility (%)": [100, 0, 0],
          "Solve Time (ms)": [10.73, 10.97, 13.53],
          "Max Comm Dist (px)": [231.62, 238.42, 181.60]}),
        ("U-Trap / Pulling Paradox",
         {"Feasibility (%)": [100, 0, 0],
          "Solve Time (ms)": [23.20, 10.36, 27.78],
          "Max Comm Dist (px)": [642.15, 601.00, 500.00]}),
    ]

    ax = axes[0]
    vals = [100, 0, 0]
    ax.bar(methods, vals, color=colors)
    ax.set_title("求解可行性 Feasibility (%)", fontweight="bold")
    ax.set_ylim(0, 110)
    for i, v in enumerate(vals):
        ax.text(i, v + 2, f"{v}%", ha="center", fontweight="bold",
                color=colors[i])
    ax.grid(axis="y", alpha=0.3)

    ax = axes[1]
    vals = [[10.73, 10.97, 13.53], [23.20, 10.36, 27.78]]
    x = np.arange(len(methods))
    w = 0.38
    ax.bar(x - w / 2, vals[0], w, color=C_PRIMARY_SOFT, ec=C_PRIMARY,
           label="L-Corner")
    ax.bar(x + w / 2, vals[1], w, color=C_ACCENT_SOFT, ec=C_ACCENT,
           label="U-Trap")
    ax.set_xticks(x)
    ax.set_xticklabels(methods, rotation=10)
    ax.set_title("平均求解时间 Solve Time (ms)", fontweight="bold")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    ax = axes[2]
    vals = [[231.62, 238.42, 181.60], [642.15, 601.00, 500.00]]
    limits = [250, 700]
    ax.bar(x - w / 2, vals[0], w, color=C_PRIMARY_SOFT, ec=C_PRIMARY,
           label=f"L-Corner (limit {limits[0]})")
    ax.bar(x + w / 2, vals[1], w, color=C_ACCENT_SOFT, ec=C_ACCENT,
           label=f"U-Trap (limit {limits[1]})")
    ax.axhline(250, color=C_PRIMARY, ls="--", lw=1)
    ax.axhline(700, color=C_ACCENT, ls="--", lw=1)
    ax.set_xticks(x)
    ax.set_xticklabels(methods, rotation=10)
    ax.set_title("最大通信距离 Max Comm Dist (px)", fontweight="bold")
    ax.legend(fontsize=9)
    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    save(fig, "08_metrics.png")


# -----------------------------------------------------------------------------
# 9) Future work visual
# -----------------------------------------------------------------------------
def diagram_future_work():
    fig, ax = new_ax(14, 7)
    text(ax, (7, 6.5), "未来工作  Future Work", size=20, weight="bold")

    items = [
        (3.0, 3.8, C_PRIMARY,   "高保真仿真迁移",
         "部署至 CARLA / AirSim\n结合 3D 射线追踪 RSSI 模型"),
        (7.0, 3.8, C_SECONDARY, "真实物理通信",
         "建模 NLoS 多径阴影衰落\n考虑建筑材质衰减"),
        (11.0, 3.8, C_ACCENT,   "多车–单机中继",
         "多 UGV 探索 + 单 UAV 中继\n拓展空地编队协同"),
    ]
    for cx, cy, c, title, body in items:
        fancy_box(ax, (cx - 1.8, cy - 1.2), 3.6, 2.4, fc="#FFFFFF", ec=c, lw=1.8)
        ax.add_patch(Circle((cx, cy + 0.9), 0.28, facecolor=c, ec="white", lw=3))
        text(ax, (cx, cy + 0.3), title, size=12, weight="bold", color=c)
        text(ax, (cx, cy - 0.5), body, size=10)

    fancy_box(ax, (1, 0.5), 12, 1.2, fc=C_PRIMARY_SOFT, ec=C_PRIMARY, lw=1.2)
    text(ax, (7, 1.3), "工程落地：Ubuntu 环境学习 + 仿真地图搭建 + ROS 集成",
         size=11, weight="bold", color=C_PRIMARY)
    text(ax, (7, 0.85),
         "学术拓展：非结构化三维城市环境、异构编队、学习型通信预测",
         size=10, color=C_MUTED)
    save(fig, "09_future_work.png")


# -----------------------------------------------------------------------------
# 10) Related work timeline
# -----------------------------------------------------------------------------
def diagram_related_work():
    fig, ax = new_ax(15, 7)
    text(ax, (7.5, 6.5), "相关工作三大主线  Related Work Landscape",
         size=20, weight="bold")

    cats = [
        (2.5, C_PRIMARY,   "UAV–UGV 协同 + 通信",
         ["LoS 几何连通性约束",
          "Wen 2026 · 动态调制矩阵",
          "DRL / 集中式能量优化",
          "Gap: 物理隔离场景\n下的 Pulling Paradox"]),
        (7.5, C_SECONDARY, "Distributed MPC",
         ["集中式 MPC 维度爆炸",
          "Wang 2025 · DMPC 防撞编队",
          "基于同构假设 / 平权控制",
          "Gap: 非对称任务下无\n跨节点妥协反馈"]),
        (12.5, C_ACCENT,   "CBF 安全关键控制",
         ["Hard-CBF 绝对前向不变集",
          "ESDF (Voxblox) 梯度 ∇h",
          "Zeng 2021 · DCBF + 松弛",
          "Gap: 多目标交集\n易退化为 ∅"]),
    ]
    for cx, c, title, body in cats:
        fancy_box(ax, (cx - 2.2, 0.8), 4.4, 5.0, fc="#FFFFFF", ec=c, lw=1.8)
        fancy_box(ax, (cx - 2.2, 5.3), 4.4, 0.5, fc=c, ec=c)
        text(ax, (cx, 5.55), title, size=12, weight="bold", color="white")
        for i, line in enumerate(body):
            y = 4.8 - i * 0.95
            bullet_color = C_DANGER if line.startswith("Gap") else C_INK
            text(ax, (cx, y), line, size=10, color=bullet_color,
                 weight=("bold" if line.startswith("Gap") else "normal"))

    save(fig, "10_related_work.png")


if __name__ == "__main__":
    diagram_overall_framework()
    diagram_three_stage()
    diagram_asym_dmpc()
    diagram_fallback_loop()
    diagram_rssi_to_cbf()
    diagram_pulling_paradox()
    diagram_contributions()
    diagram_metrics()
    diagram_future_work()
    diagram_related_work()
    print("All diagrams generated.")
