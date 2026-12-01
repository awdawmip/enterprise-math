# 本轮作者核验与执行边界

日期：2026-12-01（Asia/Hong_Kong）。作者身份 EM-DIRECT-56ED42 / TASK_RESEARCH。协作代理共享同一作者上下文，因此以下是作者核验，不是独立 Review。

## 数学检查

| 项目 | 主推导与核验 | 结果 |
|---|---|---|
| 原核任意固定正幂观察 | root 提出谱求积误差自举；sparse_centres 完成全实变量展开与完整证明；small_scale 逐项核验 | 未发现承重错误；明确补上互异零点重数约定与 Landau 原级数延拓身份 |
| 准确指数与负点计数 | sparse_centres 推导；small_scale 核验 §§1–9，root 复查范围 | 主定理与计数按固定 ε 解释 |
| 固定有限相位的源类盲区 | sparse_centres 构造；root 检查构造及适用范围 | 一般非负源反例不移植为实际素数反例；不列入 small_scale 的完整核验范围 |
| 原四分之一次方网格的统一常数 | small_scale 推导、核对 Montgomery–Vaughan 原论文；root 复查方向及闭整数费用 | 两侧 10/3；k=1 的 log r=0 情况以准确0费用单列 |
| 固定 F 的有限 Fourier 实现 | root 推导并编写实现；small_scale 检查卷积方向、系数、尾界与有限精度 | 保留原 F；有限近似无正核声明；稳定直接相位及近零 sinc 分支足以达到所列预算 |
| 相关前驱与增量范围 | locate_frontier 检查第12、13轮实际源 | 已有quarter网格、57旧中心及尾均值修正不计作本轮新增 |

详细核验说明见 arbitrary_power/AUTHOR_CHECK.md 与 fourier/FINITE_PRECISION_REVIEW.md。

## 实际有限验证

1. arbitrary_power/certificate.json：用真实第11轮原证书选取24个完整旧G区间，精确整数选点、逐窗成员核对及Fraction聚合通过；仅用摘录复跑产生相同证书字节。
2. fourier/fourier_certificate.json：新 Fourier 实现的完整 k≤4 实际运行通过，12个新观察与16次旧F_J包含检查。
3. verification/fourier_excerpt_smoke.json：默认摘录入口显式 k1 smoke 通过，3个观察与8次包含检查。
4. Fourier 摘录的309个不同素性标签与原 source_pulses 去重值一致，28条完整旧F_J区间记录逐项一致；原样本的其他外层元数据不冒称已全部复制。

## 实现修正与局限

初版以矩形复区间反复乘单位相位，会使区间包络膨胀；运行被最终宽度断言拒绝。最终版本逐频率直接计算认证 cis(m·angle)。没有把失败的区间当成有效证书。

一般 O(k) 精度证明使用近零 sinc 的整函数求值及明确绝对误差预算。实际固定证书直接区间 sin(a)/a 在所运行参数范围通过最终宽度检查；代码固定65位并不构成任意大 k 的已执行认证。当前标签摘录覆盖整数2至310，足够 k≤4；k=5 的完整源需要到352，须取得新的合法输入才能继续。

没有重跑任何前驱素数/道路/盒子集生成器，没有查询新零点，也没有进行新的素数筛。所有无界结论由证明承担，有限证书只证明实际列出的输入、实现与算术输出。

## 研究状态

AUTHOR_PROOF_AND_FINITE_CERTIFICATE。原算术无界判据仍 OPEN。未作 formal Task/CLAIM/Result、独立Review、Working Truth 或 Foundation promotion。自身 Activity 的追加记录只表示材料保存与作者进度。
