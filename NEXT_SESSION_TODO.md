# 下一次工作清单

更新时间：2026-11-28

## 一、当前进度

### 1. 论文与版本管理

- GitHub 仓库：`https://github.com/inbea3/lecture`
- 主分支：`main`
- 本地论文目录：`C:\Users\Lenovo\Documents\Codex\2026-11-26\x20\work\thesis_overleaf`
- GitHub 已包含 `main.tex`、`figures/`、检查脚本和流程图生成脚本。
- 当前 `main.tex` 使用 `\includegraphics{figures/...}` 引用 10 张 PNG，不再使用内嵌 TikZ/PGFPlots 流程图。
- 论文静态检查最近一次通过：6 章、约 44,222 个字符、文献与标签结构正常。
- Overleaf 原生 GitHub Sync 和 Git clone 在当前账户中显示为 Premium；本阶段不处理自动同步，以 GitHub `main` 分支为源文件基准。

### 2. 现有图片

论文现有 10 张图片：

- 6 张方法或流程图：
  - `research_route.png`
  - `data_audit_funnel.png`
  - `feature_construction.png`
  - `object_folds.png`
  - `episode_construction.png`
  - `adaptation_framework.png`
- 4 张真实实验结果图：
  - `main_method_comparison.png`
  - `reptile_gain_with_ci.png`
  - `spatial_structure_ablation.png`
  - `meta_gain_across_encoders.png`

四张实验结果图保留；下一阶段主要重做六张方法图。

### 3. FigFox-Gen-skill 状态

- 已安装并阅读 `FigFox-Gen-skill` 完整工作流。
- 已部署到 AutoDL：`/root/autodl-tmp/tools/FigFox-Gen-skill-local`
- 云服务器依赖安装完成，`check_installation.py` 已通过。
- 云端实验项目：`/root/autodl-tmp/has_robot_pilot`
- 首张试验图的 Methodology：
  - 本地：`C:\Users\Lenovo\Documents\Codex\2026-11-26\x20\work\figfox_research_route\methodology.md`
  - 云端：`/root/autodl-tmp/has_robot_pilot/figfox_inputs/research_route.md`
- FigFox 运行目录：`/root/autodl-tmp/has_robot_pilot/figfox_runs/research_route_v2`
- `init-style` 已运行，当前尚未执行最终图片生成；旧图没有被覆盖。

### 4. 参考证据状态

- 已查阅与机器人触觉表征相近的 Imagine2touch、VT-MUSE 等论文方法描述。
- 这些论文的在线方法图目前只能取得 PNG，不能充当 FigFox 新工作流要求的原始 SVG 图形参考；可作为科学内容证据，不能冒充 SVG 风格来源。
- 可复用 FigFox 已验证的原始 SVG 构造证据：MusicGen、CosyVoice。
- 可复用的完整配色 SVG：Distill FiLM architecture；使用冷色表达数据/已知物体学习，暖色仅强调未见物体适应。

## 二、下一次 Todo List

## A. 流程图规范化

### A0. 启动检查

- [ ] 启动 AutoDL 实例并确认 SSH 端口是否变化。
- [ ] 检查 `/root/autodl-tmp/tools/FigFox-Gen-skill-local` 和 `/root/autodl-tmp/has_robot_pilot` 是否保留。
- [ ] 检查 GitHub `main` 与本地工作区一致，避免覆盖用户新改动。

### A1. 先完成总体研究路线图试验

- [ ] 为 `research_route_v2` 编写 Context 1：领域惯例与同领域 SVG 缺口说明。
- [ ] 编写 Context 2：精确组件和关系，不沿用旧的“六个等大盒子”。
- [ ] 编写 Context 3：只选择必要的 SVG 构造证据和完整配色 SVG。
- [ ] 完成 Creative Director brief：先定配色和留白，再定框架与路线，最后放置文字。
- [ ] 完成 `figfox-generation-plan-v2`，重点表达三层逻辑：
  1. 数据与任务构建；
  2. 已知物体上的监督预训练与 shot-specific Reptile；
  3. 未见物体 K-shot、5 步 SGD 与独立 query 评价。
- [ ] 运行 FigFox preflight，消除复杂折线、文字越界和无依据模块。
- [ ] 只执行一次图片生成，输出候选文件 `research_route_figfox_v1.png`，不覆盖旧图。
- [ ] 检查真实像素：中文、箭头落点、物体隔离、support/query 独立、颜色面积和单栏缩放可读性。
- [ ] 将候选图下载到本地并与现有 `research_route.png` 并排比较。

### A2. 建立六张方法图统一规范

- [ ] 固定统一字体、字号层级、线宽、圆角、箭头、留白和颜色角色。
- [ ] 禁止大面积彩色标题条、等大卡片堆砌、装饰图标和复杂折线路由。
- [ ] 每张图只突出一个主要科学问题，图内文字控制为短语。
- [ ] 统一术语：物理物体、轨迹、support、query、episode、shot-specific Reptile、元初始化、5 步 SGD。
- [ ] 确定六张图之间不重复：
  - 总体路线图：回答整篇论文如何从数据走向结论；
  - 数据审计图：回答统计单位如何由帧变成物体级任务；
  - 特征构建图：回答 309 维结构表征如何形成；
  - 物体折图：回答未见物体如何隔离；
  - episode 图：回答 support/query 如何采样；
  - 适应框架图：回答元初始化如何在新物体上更新与评价。

### A3. 依次重做其余五张方法图

- [ ] `data_audit_funnel_figfox_v1.png`
- [ ] `feature_construction_figfox_v1.png`
- [ ] `object_folds_figfox_v1.png`
- [ ] `episode_construction_figfox_v1.png`
- [ ] `adaptation_framework_figfox_v1.png`
- [ ] 全部候选图经人工确认后才替换正式文件名。
- [ ] 替换后运行 `node check_tex.mjs`，并在 Overleaf 使用 XeLaTeX 编译检查。

## B. 正文修改

### B1. 先做结构与术语一致性检查

- [ ] 以 GitHub 中的 `main.tex` 为唯一修改源，先拉取最新提交。
- [ ] 核对摘要、引言、方法、实验和结论中的研究问题是否一致。
- [ ] 全文统一“未见物体”“少样本适应”“轨迹级样本”“结构表征”和“元初始化”等术语。
- [ ] 避免把任务写成泛化的“机器人理解未知物体”；明确本文实证任务仍是轨迹级少样本分类适应。
- [ ] 明确 Prototype 与 Reptile 回答不同问题，避免把绝对准确率和参数适应增益混为一谈。

### B2. 随新图修改对应正文

- [ ] 为每张图增加“图展示什么、为什么这样设计、读者应得到什么结论”三部分解释。
- [ ] 总体路线图放在第一章研究边界与技术路线部分，正文引用三层逻辑。
- [ ] 数据审计图补充帧、轨迹、标签、物体和 episode 的统计单位差异。
- [ ] 特征图解释 44×7+1=309 维以及保留通道身份的意义。
- [ ] 物体折图明确重量变体不能跨折，测试物体不参与预训练与元训练。
- [ ] episode 图明确 support 来自 official train、query 来自 official test，且每格代表完整轨迹。
- [ ] 适应框架图明确每个 episode 独立复制参数，适应后参数不跨任务共享。

### B3. 重点提升初稿质量

- [ ] 重写中文摘要：研究问题、数据、协议、方法、主要结果、边界各占明确位置。
- [ ] 同步修改英文摘要，避免逐字直译。
- [ ] 检查第一章相关研究现状，补足“触觉元学习与未见物体适应”的研究空缺证据。
- [ ] 检查第三、四章是否存在方法描述重复，合并重复段落。
- [ ] 第五章增加结果数字对应的解释，区分观察、推断和局限。
- [ ] 在局限部分明确：数据集规模、单一传感器、任务仍为分类代理、外层只有 5 个物体折。
- [ ] 结论不夸大“理解物体”或真实机器人在线部署能力。
- [ ] 清理所有 `\todo{}` 占位符并补全封面个人信息。
- [ ] 检查参考文献格式、文内引用位置和图表标题。

### B4. 最终验证与提交

- [ ] 运行 `node check_tex.mjs`。
- [ ] 检查所有 `figures/*.png` 路径和大小写。
- [ ] 在 Overleaf XeLaTeX 编译，检查目录、浮动图位置、中文字体和交叉引用。
- [ ] 提交 Git commit，说明正文修改和图片修改范围。
- [ ] 推送 GitHub `main`，再手动更新 Overleaf。

## 三、下一次建议的直接启动指令

下一次开始时直接执行：

> 继续论文工作。先读取 `NEXT_SESSION_TODO.md`，连接 AutoDL，从 A1 的 `research_route_v2` Context 1 开始，完成 FigFox 总体研究路线候选图；不要覆盖旧图。候选图确认后再进入正文修改。

