# 有限高度严格正性、四分之一次方采样与负例计数 · 第12轮

日期：2026-11-30（Asia/Hong_Kong）。作者 EM-DIRECT-E7559A / TASK_RESEARCH。
沿用 Activity RA-D2F111EA1C0D4B1DBEFBC1B4。

从 REPORT.md 阅读综合结果。主结论是原核 G 在每个实数
1≤x≤3×10¹⁹ 上满足 G(x)>sqrt(x)/50；这是采用已发表有限高度零点验证的
无条件有限区间结论。新的同核观察网格每个中心窗只用约X^(1/4)个节点。
准确能量指数与负例数量判据把无界开放任务进一步明确。

## 文件入口

- finite_height/FINITE_HEIGHT_SIGN_TRANSFER.md：完整道路低谱恢复、未知高尾、
  平方主项、四段无间隙接合，以及不同a=16核到10²¹的附加实例。
- finite_height/SOURCE_NOTES.md：三份实际采用的外部论文及条款范围。
- continuous_sign/CONTINUOUS_SIGN_AND_SQUARE_BRIDGE.md：全实初段正性、
  归一化段内极值、尖锐逐源误差阈值和真实素数平方桥。
- continuous_sign/QUARTER_POWER_SINGLE_KERNEL_GRID.md：实际素数导数跳跃、
  整数Green和式、双向能量支付和四分之一次方采样判据。
- SPECTRAL_EXPONENT_AND_EXCEPTION_COUNTS.md：最右零点上确界、准确单侧能量
  指数、整数及稀疏节点负例计数、移动匹配和未决区间。
- kernel_ratio/VARIABLE_RATIO_KERNEL_AND_BIAS.md：一般固定倍率、准确偏置、
  唯一小倍率阈值、较短源跨度及通用有限高度费用。
- VALIDATION.md、AUTHOR_CROSSCHECKS.md及分支核对文件：实际作者核验与费用。
- CONTEXT_PROVENANCE.json、DEPENDENCIES.json、MANIFEST.json：规范快照、
  冻结科学前驱、固定输入及文件身份。

## 统一复算

完整包在 previous/riemann_single_kernel_bias_convex_fiber_20261130
保存第11轮全包及其全部递归依赖。需要Python3标准库；在本目录运行：

    python replay.py

开发目录可明确给出完整前驱：

    python research_round12/replay.py --previous deliverables/riemann_single_kernel_bias_convex_fiber_20261130

统一入口先核对前驱固定文件SHA256，仅重现本轮4份新证书，写入临时目录并
逐字比较。顺序为倍率、连续全区间、四分之一次方网格、有限高度常数接合。
归档证书主程序不执行。导入旧区间原语发生的初始化有实际费用；本轮重放
也是一次额外执行，不按零成本报告。

## 范围与发布

本轮采用P000 / Heartbeat X6固定原生轴的辅助标量观察。完整整数及合数背景、
原1/n、原完整道路前史和真实闭端点保留。有限区间上界不会自动变成无界
正性；a=16的10²¹上端不属于原a=2核。未获得实际无界负例计数上界，
也未以这些辅助观察宣称原生全状态等价或真实骨架控制完成。

作者研究、复算、作者交叉核对分别记录。未新增formal Result或独立Review；
历史NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED不变。完整交付包附实际发布
回执；源码不预填未来提交或保存状态。
