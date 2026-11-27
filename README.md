# 机器人触觉少样本适应论文

- 主文件：`main.tex`
- 文件结构：中英文摘要、目录、六章正文、参考文献
- 图表：统一存放在 `figures/`，由 `main.tex` 使用 `\\includegraphics` 引用
- 参考文献：使用 `thebibliography` 内嵌，不依赖 `.bib` 文件
- 推荐编译器：XeLaTeX
- 静态检查：运行 `node check_tex.mjs`
- 科研流程图重绘：运行 `python scripts/redraw_figures.py`（脚本中的输出目录需与运行环境一致）

## 协作约定

- GitHub `main` 分支是论文源文件的版本基准。
- 修改前先拉取最新提交，修改后提交并推送。
- Overleaf GitHub Sync 需要 Premium；未开通时从仓库下载 ZIP 后在 Overleaf 中更新，避免同时在两端修改同一文件。

上传前需要用户补充的个人信息位于封面：

1. 学院名称
2. 专业名称
3. 学号
4. 指导教师姓名与职称

当前作者沿用原 Overleaf 项目的 `Jing Mu`。论文题目暂定为：

> 面向未见物体的机器人触觉少样本适应研究——基于监督预训练与Reptile元学习

正文中的实验数值来自已完成的五折物理物体隔离实验。折级置信区间在文中被明确表述为描述性区间，未将重复 episode 当作独立物理物体。
