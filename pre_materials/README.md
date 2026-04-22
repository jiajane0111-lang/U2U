# 非对称 DMPC–CBF 空地协同路径规划 · 答辩汇报材料

本目录为论文《基于非对称 DMPC 与控制障碍函数的空地协同通信中继路径规划》
（黄家键 / HKUST(GZ)）的汇报材料，在现有初稿 LaTeX + 既有 PPT 基础上
重新生成统一视觉主题的框架图、PPT 与 PDF。

## 目录结构

```
pre_materials/
├── make_diagrams.py     # 用 matplotlib 绘制全部框架图 (纯代码生成)
├── build_ppt.py         # 用 python-pptx 组装完整 PPT (统一主题)
├── diagrams/            # 生成的所有框架图 PNG
├── preview/             # PDF 每页的 PNG 预览
├── presentation.pptx    # 最终 PPT 文件 (16:9, 25 页)
└── presentation.pdf     # 导出的 PDF 版本 (可直接用于汇报)
```

## 图表列表 (`diagrams/`)

| 文件 | 内容 |
| --- | --- |
| `01_overall_framework.png` | 总体 4 层架构：感知 / DMPC / 兜底 / 执行 |
| `02_three_stage.png` | 三阶段任务策略：Deploy / Cooperate / RTL |
| `03_asymmetric_dmpc.png` | 非对称 DMPC 主从架构 + 反馈闭环 |
| `04_fallback_loop.png` | 事件触发兜底控制 6 步闭环 |
| `05_rssi_cbf.png` | RSSI → 距离 → DCBF 软约束 三联图 |
| `06_pulling_paradox.png` | Hard-CBF 崩溃 vs. 本文 UGV 悬停等待 |
| `07_contributions.png` | 三大核心贡献总览 |
| `08_metrics.png` | Ours vs. Hard-CBF vs. CMPC 定量对比 |
| `09_future_work.png` | 未来工作三方向 |
| `10_related_work.png` | 相关工作三主线 Landscape |

## PPT 页面结构 (25 张)

1. Title (封面：中英双语标题 / 作者 / 导师 / 学校)
2. Outline (5 大模块目录)
3. Section Divider — 01 Problem
4. Problem Definition (背景 × 拉扯悖论 × 三个 RQ)
5. Section Divider — 02 Related Work
6. Related Work Landscape (三主线综览)
7. Research Gap & Bridge (Gap 与突破对比)
8. Contributions (三大贡献)
9. Section Divider — 03 Methodology
10. Asymmetric DMPC Architecture
11. Three-Stage Mission Strategy
12. Overall Framework
13. Communication Modeling (RSSI → CBF)
14. UGV Leader 局部优化
15. UAV Follower 局部优化
16. Dynamic Event-Triggered Fallback
17. Section Divider — 04 Experiment
18. Pulling Paradox Before/After
19. Experiment Setup
20. Qualitative Results (L 型 / U 型)
21. Quantitative Comparison
22. Conclusion
23. Section Divider — 05 Future Work
24. Future Work
25. Q & A

## 重新生成

```bash
pip install python-pptx matplotlib pillow
sudo apt-get install -y libreoffice-impress fonts-noto-cjk poppler-utils

python3 make_diagrams.py   # 生成 diagrams/*.png
python3 build_ppt.py       # 生成 presentation.pptx
soffice --headless --convert-to pdf presentation.pptx   # 导出 PDF
```

## 设计说明

- 统一主题：蓝色主色 `#2563EB` + 绿/琥珀/紫/红五色系辅助
- 所有框架图均由 `matplotlib` 纯代码生成，保证矢量可读 & 易改
- 公式文本使用 `Segoe UI`，中文使用 `Noto Sans CJK SC`
- 16:9 宽屏布局，每页含统一页眉、页码、页脚带署名
- 学习参考的开源项目：excalidraw-diagram-skill · LandPPT · PPTist · ppt-master · AiPPT
