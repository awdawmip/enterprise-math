# 固定基点法在 R17 单坐标上的不变区间

独立作者补充。固定原四轮证书的 \(X=16,R=3,W=2\)、坐标 \((18,20)\) 与目标 \(Q(e_{18}+\tfrac14e_{20})\)。出发点仍为 \(e_{18}\)，修正仍沿 \(e_{20}\) 并使用原固定逆。对这个标量问题，原迭代在 \(0\le s\le\tfrac14\) 有严格不变区间及几何收敛率。下面还给出同一公式在实标量域的收敛区间。原四轮记录和回放清单沿用原件。[固定四轮证书](https://github.com/awdawmip/enterprise-math/blob/0d7e8a42a2c80785a964fefc074ea99c581ead46/research_notes/portable_direct/rst_real_quadratic_rounds_20261208_independent/REPORT.md) · [原任务](https://github.com/awdawmip/enterprise-math/blob/bde41c47ac7732b59bd1bb1939fe312e102a116e/research_tasks/RS-RST-EXACT-QUADRATIC-REPAIR-20261204.md)

## 从冻结读出取得二次项

原除数权在 \(R=3\) 时为 \((\lambda_1,\lambda_2,\lambda_3)=(5/2,-2,-3/2)\)，故 \(b(18)=-1\)、\(b(20)=1/2\)。在整数窗 \(x=16,\ldots,32\) 内，\(v_{18}(x)=-2(1/x-1/18)\) 只在 \(x=16,17\) 非零，\(v_{20}(x)=1/x-1/20\) 只在 \(x=16,17,18,19\) 非零。这直接给出
\[
 Q(e_{18}+s e_{20})=A+2Gs+Ds^2,\quad
 A=\frac{353}{1498176},\qquad
 G=-\frac{77}{332928},\qquad
 D=\frac{14705161}{54084153600}.
\]
记 \(t=1/4\)、\(\beta=-2G\)、\(k=D/\beta=14705161/25017300\)。\(\beta,k>0\)，而 \(2kt=14705161/50034600<147/500\)。[冻结 R17 核](https://github.com/awdawmip/enterprise-math/blob/e59dc377f8a387f2bb39d8cda0d208c8d74987da/research_notes/portable_direct/rh_composite_blocks_power_windows_two_box_20261203_e7559a/REPORT.md#L51) · [精确复算](verify_scalar_invariant.py)

## 不变区间、残差与累计位移

条件性的固定基点残差恒等式来自原残差工具包。本补充直接用冻结 Gram 的两个向量确定这个实例的有效区间和误差率。[原方法报告](https://github.com/awdawmip/enterprise-math/blob/28502ea8ceaf35e83810d46b10d8e279a383a56d/research_notes/portable_direct/ai_residual_toolkit_20261203_7f8477/REPORT.md)

原残差为 \(r(s)=Q(e_{18}+t e_{20})-Q(e_{18}+s e_{20})\)。原固定逆 \(L(r)=r/(2G)\) 给出
\[
 F(s)=s+L(r(s))=t-k(t^2-s^2),\qquad
 F(s)-s=(t-s)[1-k(t+s)].
\]
对每个 \(0\le s<t\)，有 \(s<F(s)<t\)，且 \(F(t)=t\)。于是从任何 \(s_0\in[0,t]\) 出发，\(s_j\) 单调趋于 \(t\)。令 \(q=2kt\)，则
\[
 0\le t-s_j\le q^j(t-s_0),\qquad
 |r(s_{j+1})|\le q|r(s_j)|,\qquad
 \sum_{j\ge0}|L(r(s_j))|=t-s_0.
\]
第一式来自恒等式 \(t-F(s)=k(t+s)(t-s)\)。第二式使用 \(|r(s)|=\beta(t-s)[1-k(t+s)]\)，其后一个因子在轨迹上为正且随 \(s\) 递增而递减。最后一式由步长非负后逐项相加得出。原始出发点 \(s_0=0\) 的总位移恰为 \(1/4\)，原 Gram 读数趋于同一目标。该位移仅沿冻结的单一允许方向。[四轮及区间端点复算](verify_scalar_invariant.py)

在同一实标量公式中，另一固定点为 \(p=1/k-t=85364039/58820644>t\)，而 \(F(s)-s=k(s-t)(s-p)\)。由于 \(F\) 为偶函数且在非负轴递增，\(|s_0|<p\) 时首步落入 \([F(0),p)\)。此后在 \(t\) 下方单调上升，在 \(t\) 上方单调下降，两个方向都趋于 \(t\)。\(|s_0|=p\) 时首步到 \(p\)，对应同一个标量目标读数。若 \(|s_0|>p\)，首步高于 \(p\)，以后严格递增，唯一可能的两个有限固定点都在轨迹下方，故轨迹趋于 \(+\infty\)。这把原实例的初值范围精确分开。多坐标 Gram 修正及一般受限算子的收敛仍留在原任务。
