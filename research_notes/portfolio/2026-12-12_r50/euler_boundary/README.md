# OAI003 主行 Euler 修正的自然边界与零点分布

**主行修正 $H_\eta$ 恰可亚纯延拓到 $\Re x>1/3$。直线 $\Re x=1/3$ 的每一点都有全局零点从右侧逼近，因此不能穿过其中任何一点亚纯延拓。** 这个结论对艾森斯坦域 $F=\mathbf Q(\sqrt{-3})$ 的每个固定有限阶目标 $\eta$ 及固定有限删素集 $S$ 都成立，$S$ 须包含 $6$ 以上和特征表示的全部坏素理想。

对象由 [主行局部式](divisor.md) 定义。对好素理想 $p$，记 $Q=Np$，以 $\alpha$ 表示生成元除以模长，$\psi=\bar\alpha^6\eta^6$。初始于 $\Re x>2/3$ 的乘积是
$$
 H_\eta(x)=\prod_{p\notin S}
 \frac{(1-Q^{-2})[1-(1-Q^{-1})\eta(p)Q^{-x}-\psi(p)Q^{2-6x}]}
 {(1-\eta(p)Q^{-x})(1-\psi(p)Q^{3-6x})}.
$$
令 $X\to\infty,\ L=\log X,\ \delta=1/(6 X^{1/3}L)$，记 $N_X(J)$ 为
$$
 1/3+\delta<\Re x<5/13,\qquad \Im x\in J
$$
内的 $H_\eta$ 零点总重数。计的是扣完分母抵消之后的零点。

## 主要结果

| 高度范围 | 结论 |
| --- | --- |
| 固定正长度区间 $J$ | $\displaystyle N_X(J)=\frac{2}{\pi^2}\lvert J\rvert X+O_{\eta,S,J}(X/L)$ |
| 固定非零高度 $t$ | 整个 $1/3<\Re x<5/13$ 在该高度的零点总重数至多 $2$ |
| 实轴 | $\displaystyle N_X(\{0\})\sim\sqrt X/(eL)$，全部为单根，$e$ 为 $\eta$ 限制到有理主理想后的阶 |
| 主特征，$J=[\pi/L,3\pi/(2L)]$ | $\displaystyle N_X(J)\sim6\sqrt X/L^2$ |
| 主特征，$J=(0,A/(\sqrt X L)]$，$A<\sqrt3/2$ 固定正数 | 充分大 $X$ 时无零点 |
| 同一窄窗，$\sqrt3/2<A<\sqrt3$ | 零点数的首项与 $n^2+n+1$ 素数值计数的首项等价，见式 (21) |

1. [阶数式和抵消位置预算](divisor.md) 以本原循环词作有限抽取。分母重数可随角指标增大。通过赋值和六指数特例，证明同一位置至多两个局部根，故只需扣除分母零点的不同位置。[角型 Hecke 估计](hecke.md) 给出随角频率一致的单位高窗预算及素理想扇形定理。
2. [计数定理](count.md) 给更精细的连续主项，误差 $O(X\exp(-c\sqrt L))$，并分析宽度 $1/L$ 及更窄窗口的极限。[主特征的次级尺度](edge.md) 处理首项消失的区间，给出跨越 $\pi/(2L)$ 的统一渐近式。
3. [水平线定理](horizontal.md) 给出实轴的精确局部根来源及全局留存率。[格点行计数](lattice.md) 证明主特征在 $1/(\sqrt X L)$ 尺度的上半窗中，零点数由有限个 $n^2+bn+b^2$ 的素数值计数给出，误差 $O_{A,S}(X^{1/3}L^2)$。该结果没有给出这些多项式的素数值渐近式。
4. [实段正性](positive.md) 用整数区间证明前 1024 个纯角型 $L$ 函数在 $[0,1]$ 上均为正。主特征且只删 $6$ 上方时，$H_1$ 在 $[2051/6151,1/2)$ 恰有 95 个实单零点，无极点。[低带最右零点](rightmost.md) 在 $7$ 上方两个素理想都保留时定位到一对实际全局单零点，实部在 $(0.37465508,0.37465510)$，虚部绝对值在 $(0.15429135,0.15429137)$。有限删集扩大时应按各节条件使用。

## 主行信号的含义

若乘上穿过该直线仍亚纯且非恒零的固定因子，自然边界保持。否则将所得延拓除以该因子就能延拓 $H_\eta$。因此同一障碍适用于
$$
 Q_\eta(x)=\frac{H_\eta(x)}{L^S(x,\eta)},\qquad
 K(x)=e^{(x-5/6)^2}Q_\eta(x)
$$
及其非恒零的有限紧支撑 Mellin 整权乘积。对任一固定紧高度窗，若乘因子在整个相应闭矩形邻域亚纯且非恒零，零点重数总数的改变量也只有 $O(1)$。这不限制其他行相加后可能发生的消去。本文未给出原稿目标的无零区、RH、完整物理探针的延拓或原生 BRC 实现。

## 复算

本目录下执行。三个程序都只用 Python 标准库，断言须启用。

```sh
python3 -B real.py | cmp - real.json
python3 -B rightmost.py | cmp - rightmost.json
python3 -B check.py | cmp - check.json
```

[实段程序](real.py) 和 [矩形程序](rightmost.py) 分别给出 [实段证书](real.json) 及 [矩形证书](rightmost.json)。[补充复算](check.py) 核对 784 个局部代入、总次数 40 以内的循环词恒等式、赋值分支及至 $10^6$ 的 39,231 个分裂有理素数的扇形表示。[输出](check.json) 同时列出下述六份项目内前件的 SHA-256。渐近论证及自然边界另由正文证明。

## 归属和证据范围

2026-12-12，母题 `MP-OAI003-QUASI-RIEMANN`，EM-DVR-3EFD0A，知情 Driver 作者研究，PORTABLE，未独立审查或准入。原始 [任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-OAI7-003-A-20261007-6F2A81.md) 和 [发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-OAI7-003-A-20261007-6F2A81/TP2-0CB17104C1E8768229DA.json) 用于锁定来源和母题。这里推进主行 Euler 支线，未领取或完成该任务的 theta 支持审查。

* [外部原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L5501-L5556) 固定 blob `268c4e3206d460c617d3d2129742a72b831b3def`，局部变量见 [3847 行起](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L3847-L3916)。对本文明确定义的乘积，证明使用经典 Hecke 理论。用于该稿时，以局部恒等式和主行识别为输入。
* [EM-DIRECT-0C386E 的循环词抽取](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r1_oai003_euler_necklace_9449fdde.md) 已给延拓到 $\Re x>1/3$。[前件 ee0ab8c6 的阶数式](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/2026-12-02_r4_oai003_principal_divisor_ee0ab8c6.md) 已处理 $\Re x>5/13$。两项归属保留。
* R48 的 [Mellin 权与极点计数](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portfolio/2026-12-05_r48/mellin/README.md) 及 [信号端点下界](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portfolio/2026-12-05_r48/mellin/signal.md) 属上方带区的另一结论。

下一步可尝试在式 (18) 的窄窗内排除任一实际抵消。例如先只看 $b=1$ 的行，通过 $s=(a+6b')x-2b'$ 的高度约束判断纯角型 $L$ 的零点能否落在指定局部根上。当前仍允许至多 $O(X^{1/3}L^2)$ 的损失。
