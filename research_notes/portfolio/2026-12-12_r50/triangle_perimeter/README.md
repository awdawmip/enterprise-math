# 把点数误差压到纯周长级，会排除连续均匀的三角格方向

R50，2026-12-13。母题 `MP-OAI090-TRIANGULAR-UNIVERSAL-OPTIMALITY`。知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究，未独立审查或准入。以下只用外部欧氏平面，所有结果无须高斯插值假设。

[前稿](../triangle_limits/README.md)问到能否在最小间距 $d$ 和纯 $O(R)$ 点数误差下保留任意方向分布。**不能。** 若方向分布有全尺度极限，则其闭支撑必须是零长度的有限熵集。这排除了均匀方向分布，也排除了在整个方向圆上稠密的可数原子分布。只要允许乘一个任意慢地趋于无穷的因子，前稿就能实现所有概率分布。这里的必要界只用中心窗的单侧点数下界。

## 1　假设和必要界

令 $d^2=2/\sqrt3$，$X\subset\mathbf R^2$ 的任意两异点距离至少 $d$。固定中心圆盘或方窗 $\Omega$，分别取单位半径或单位边长。对所有充分大的实数 $R$，设
$$
                \#(X\cap R\Omega)\ \ge\ |R\Omega|-C R ,
                   \qquad C\ge0.                                     \tag{1}
$$
反向上界 $|R\Omega|+O(R)$ 自动成立。设 $\Theta=\mathbf R/(\pi/3)\mathbf Z$，以 $\theta\mapsto e^{-6i\theta}$ 视作周长归一为一的单位圆。方向分布 $\nu_R$ 可取[前稿 (5)](../triangle_limits/local.md)所选实际面邻方向的经验分布，异常点任意。也可用[首圈观测 (13)](../triangle_limits/edge.md)，即取非负光滑径向函数 $\chi$，支撑在 $d/2<|x|<3d/2$ 且在 $|x|=d$ 取一，用有序异点对形成
$$
 \frac{1}{6\,\#(X\cap R\Omega)}\sum_{x,y\in X\cap R\Omega,\ x\ne y}
   \chi(y-x)\,\delta_{\arg(y-x)\bmod\pi/3}.
$$
两者的弱极限相同。

**定理。** 若 $R\to\infty$ 时 $\nu_R\to\nu$，令 $E$ 为 $\nu$ 的闭支撑。则
$$
        |E|=0,\qquad
        \sum_{I\in\operatorname{Comp}(\Theta\setminus E)}
                   |I|\log(e/|I|)\ \le\ C_*(1+C).                    \tag{2}
$$
各开弧长均按整个方向圆长度一计算，$C_*$ 为绝对常数。这是 Beurling–Carleson 零集条件。特别，若支撑是等间距的 $m$ 个方向，无论各质量多小，均有 $1+\log m\le C_*(1+C)$。

**必须区分单个子列。** 证明先将宏观角度场压到只有跳跃导数的有界变差函数。再用全尺度收敛，把分布读在几乎每个同心圆或同心方边上。第二步只知道孤立的取极限子列时不能照用。对任意子列仍有[宏观角度场的跳跃界](entropy.md)。本稿没有宣称 (2) 是全部可实现方向分布的充分条件。

## 2　证明思路与可实现部分

1. [从三角剖分到两个复函数](field.md)。把点集饱和后，截断 Voronoi 胞给出非负的局部面积余量。每个近正三角形有一个把它送回标准等边三角形的仿射映射。其复线性系数取六次方后不再需要统一编号。相邻面上的切向一致性使一个一阶微分式的边误差变为余量的平方。
2. [圆盘扩张和极限导数](growth.md)。围住大误差三角形，扩张和合并圆盘。选择一个扩张时刻，在圆周上付出的总变差比原代价少一个对数因子。由此极限场的导数集中在可数个一维 Hausdorff 测度有限的集合上，并定量控制跳跃。
3. [切片和支撑熵](entropy.md)。以有界变差函数的标准分解、链式法则和切片定理，把跳跃界传到一维。对跳跃值构造有限连通图，按圆周间隙求最小生成树代价。
4. [可实现性与非对称截取](sectors.md)。任意有限支撑的概率分布都可在纯 $O(R)$ 条件下实现，常数可取 $O(m+1)$，包括所有平移窗，最小间距恰为 $d$。对指定中心窗可使第一圈闭圆截取极限为 $H_\nu/2$。同一方向也能靠两侧相位差使指定一对倒格点的截取比例达到
$$
               \tfrac12+\tfrac{\log2}{\pi}\sin\varphi ,
$$
因而仅给角度分布仍未确定第一圈的临界截取。

## 3　复算与边界

在本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI -S verify.py | cmp - results.json
```

[程序](verify.py)和[结果](results.json)核对六重不变量、切向消去的多项式阶数、扩张尺度、有限圆周最小生成树和相位系数。连续估计、测度极限及切片由正文证明。

沿用 [R50 截断胞](https://github.com/awdawmip/enterprise-math/blob/60a516874c8f73afd22b935c3bda455e7ff6dde7/research_notes/portfolio/2026-12-12_r50/triangular/geometry.md)第 2、3 节与[前稿](../triangle_limits/README.md)的角度、衍射记号。接续 [OAI090-C](../../../../research_tasks/RS-OAI7-090-C-20261007-6F2A81.md) 非周期界面的几何部分。冻结外稿仍为 `EXTERNAL_SOURCE_RESEARCH_NOT_ADMITTED`。未重做原任务的检查器、无穷校正或审查，未转移到原生 X6、三元更新或动力学。下一问是在 (2) 允许的无限零集上，哪些质量分配能以纯周长代价实现。
