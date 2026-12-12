# A3 Beltrami 参考流的全频合消、精确高频极限与因果逆

母题 `EM-NS-BRC-JITTER-REGULARITY-PROGRAM-20260917`，2026-12-13，知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究，未独立审查、未准入。沿用[因果对称反馈任务书](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_tasks/NS_BRC_CAUSAL_SYMMETRIC_FEEDBACK_20260917.md) `TP2-8C2E04B5D6F90123BC45` 的经典周期不可压缩方程及全模轨道范数。任务和[原执行者的交叉剪切结果](../../../../research_artifacts/mcp/RS-NS-BRC-CAUSAL-SYMMETRIC-FEEDBACK-20260917/MCP-c618a61189764f23846a391a08518a1a/8f9cf55342851b8600f6/NS_FEEDBACK_EXACT_CROSS_SHEAR_NULL_COUPLING_20261116.md)均保留原有归属。本稿没有执行原生心跳、BRC–Shor 或原生残差研究。

**结果。** 对正螺旋度、六个单位系数的 A3 单壳参考流 $v=Ae^{-2\nu t}a$，以下常数对任意相容复相位成立。扰动与外力可含全部非零频率及两种螺旋度。记 $T$ 为单位振幅下、绝对旋度缺陷度量中由负缺陷到正缺陷的交叉块，$K$ 为完整的零缺陷壳。

| 量 | [此前的逐对估计](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_notes/portable_direct/2026-12-02_r6_ns_a3_paired_schur_triangular_localization_875c45a8.md) | 本稿 |
|---|---:|---:|
| $\|T\|$ 的全频上界 | $\sqrt{27\sqrt3}/2$ | $C=281\sqrt2/150<2.65$ |
| $\|T\|_{\rm ess}$ | 至多 $\sqrt{15/2}$ | 精确代数值 $2.3215217976\ldots$ |
| 单位振幅下到 $K$ 的强迫算子范数平方 | 至多 $9\sqrt2$ | 精确值 $B^2=(3+4\sqrt2+3\sqrt3+\sqrt{25-16\sqrt2})/8$ |
| 因果逆上界中 $x=A/\nu\to\infty$ 的指数系数 | $\sqrt{27\sqrt3}/4$ | $C/2<1.325$ |
| 除增长积分的指数外，逆上界的前因子阶数 | $O(1+x)$ | $O(1)$ |

减去任一有限秩算子后，交叉块范数仍不小于上述本质范数。沿本稿度量逐时取标量能量增长率，即使每一时刻都最优，其大振幅累积指数的首项系数也至少为 $1.16076$。这给出该方法的障碍，实际因果逆能否具有次指数增长仍待判定。本文未证明双壳热参考流的同一界，未证明任意初值的全局正则性。

[全频上界与壳的精确 Gram 矩阵](global.md) · [高频极限及代数极值证明](essential.md) · [标准库复算](verify.py) · [输出](results.json)

## 1　定义、来源与有序演化

以下文献位置均固定于公开提交 `aa265ec00181a448686c10b10fde15e9dae7bf0c`。原始[频谱参考流 §§1–6](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_notes/ns-spectral-reference-20260909.md)与[因果逆 §§1–4](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_notes/ns-causal-inverse-newton-basin-20260909.md)给出参考、范数、存在唯一性和收缩接口。沿用[缺陷度量稿](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_notes/portable_direct/2026-12-02_r6_ns_a3_helicity_defect_causal_inverse_bd07e7f0.md) (1)–(3)、[单移位稿](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_notes/portable_direct/NS_A3_SHARP_SHIFT_AND_SHELL_CAUSAL_BOUND_20261202_c75de63b.md) §§4–5 和表中逐对估计的变量。本文新增应变乘法表示、标量分离与剩余投影估计、壳的合并谱、本质范数、时间权重及逐时方法的下限。无历史优先权声明。

在归一三维环面上取实值、零均值、无散场，Fourier 频率来自 $\mathbf Z^3\setminus\{0\}$。$\Lambda=\sqrt{-\Delta}$，$\mathbb P$ 为向零均值无散空间的 Leray 投影，$P=\sqrt2$。令
$$
\mathcal A=\{\pm(1,1,0),\ \pm(1,0,1),\ \pm(0,1,1)\}.
$$
参考 $a$ 的频率支撑为 $\mathcal A$，$|a_p|=1$，$a_{-p}=\overline{a_p}$，$i p\times a_p=P a_p$。于是 $v=Ae^{-2\nu t}a$ 为精确解，$\nu>0,\ A\ge0$。记
$$
 F=\operatorname{curl}-P I,\quad K=\mathbf1_{\{0\}}(F),\quad Q_\pm=\mathbf1_{\{\pm F>0\}},\quad
 Q=Q_++Q_-,\quad J=\operatorname{sgn}(F).
$$
$K$ 含半径 $P$ 上全部正螺旋度模。$Q_-$ 含所有负螺旋度模以及半径一的正螺旋度模。

写 $\mathcal B_s(f,g)=\mathbb P[(f\cdot\nabla)g+(g\cdot\nabla)f]/2$。它等于 $-\mathbb P[f\times\operatorname{curl}g+g\times\operatorname{curl}f]/2$。对单位螺旋基 $e_r(p)$，$i p\times e_r(p)=r|p| e_r(p)$，输出 $(k,\tau)$ 的系数是
$$
\frac12\sum_{p+q=k}\sum_{r,s=\pm1}
 (r|p|-s|q|)\,[\overline{e_\tau(k)}\cdot(e_r(p)\times e_s(q))]\,
 f_{p,r}g_{q,s}.
\tag{1}
$$
点积用双线性延拓，星号表示共轭转置。对非共线三元组取 $n=(p\times q)/|p\times q|$，在该三元组内用 $e_r^0(p)=(n+i r\widehat p\times n)/\sqrt2$，$\widehat p=p/|p|$。展开两次叉积，方括号在这套基中等于
$$
-\frac{|p\times q|}{2\sqrt2\,|p|\,|q|\,|k|}
 \big(rs|k|+\tau s|p|+\tau r|q|\big).
$$
例如 $n\times(\widehat q\times n)=\widehat q$，且 $\widehat q\cdot(\widehat k\times n)=-|p\times q|/(|q||k|)$。回到固定基 $e_r(p)=\zeta_{p,r}e_r^0(p)$ 时还需乘 $\overline{\zeta_{k,\tau}}\zeta_{p,r}\zeta_{q,s}$，每一支按其自身的 $n$ 计算。共线时投影为零。式 (1) 保留有序标签、半径、螺旋度和同输出各支的相位。

设 $D=\mathbb P(a\times\cdot)$，$v(t)$ 的振幅另记为 $\lambda(t)=Ae^{-2\nu t}$。线性化方程为
$$
 h_t+\nu\Lambda^2 h=\lambda(t)DFh+g .
$$
以 $H_b=e^{-\nu b\Lambda^2}$ 记自由热半群，定义演化族
$$
 U(t,s)=H_{t-s}+\int_s^t H_{t-r}\lambda(r)DF\,U(r,s)\,dr .
\tag{2}
$$
于是 $h(t)=U(t,s)h_s+\int_s^t U(t,r)g(r)\,dr$。可先对光滑数据或保留整对频率的 Galerkin 空间写 (2)，反复代入只出现 $s<r_1<\cdots<r_j<t$，乘积从左到右依次为 $H_{t-r_j}\lambda(r_j)DF$ 直至 $H_{r_2-r_1}\lambda(r_1)DF H_{r_1-s}$。下文的能量界独立于截断。用前述全模存在唯一性和稠密性延拓到轨道空间，Duhamel 积分按该空间中的连续延拓理解。没有交换不同时间的生成元。

置 $z=|F|^{1/2}Qh$。记 $W=|F|^{1/2}Q D Q|F|^{1/2}$，$T=Q_+WQ_-$，则
$$
 z_t+\nu\Lambda^2z=\lambda(t)WJz+|F|^{1/2}Qg,\qquad
 (Kh)_t+2\nu Kh=Kg+\lambda(t)K D J |F|^{1/2} z .
\tag{3}
$$
$W$ 作为 Fourier 型为斜 Hermite，故 $S_0=(WJ-JW)/2$ 只含两个异号块 $-T,-T^*$。在计算同号抵消之前没有取绝对值。$B$ 是 $\Lambda^{-1/2}K D J|F|^{1/2}$ 在 $Q$ 上的范数。

## 2　全时段估计与壳的时间权重

固定 $s\ge0$，记 $c=3\nu/4$，$Y_s=L^2([s,\infty),\dot H^{-1/2})$，
$$
 \|h\|_{X_s}^2=\sup_{t\ge s}\left(\|\Lambda^{1/2}h(t)\|_2^2+
 c\int_s^t\|\Lambda^{3/2}h(r)\|_2^2\,dr\right).
$$
令 $x_t=\lambda(t)/\nu$，$\delta=1-\sqrt{2/3}$，$\Delta=1+\sqrt2$。在 $Q$ 上 $\delta\Lambda\le |F|\le\Delta\Lambda$。用
$$
 \Gamma(x)=\frac14\int_0^{Cx}[\sqrt{1/16+4u^2}-1/2]_+\frac{du}u,\qquad
 I(x)=\frac12\int_0^x y e^{-2\Gamma(y)}\,dy .
$$
则对任意初值和外力都有
$$
 \boxed{\displaystyle
 \|h\|_{X_s}\le M(x_s)
 \left(\|\Lambda^{1/2}h_s\|_2^2+\nu^{-1}\|g\|_{Y_s}^2\right)^{1/2},\qquad
 M(x)=\left\|\begin{pmatrix}
  \sqrt{\Delta/\delta}\, e^{\Gamma(x)} & 0\\
  B\sqrt{\Delta I(x)}\,e^{\Gamma(x)} & 1
 \end{pmatrix}\right\|_2 .}
\tag{4}
$$
矩阵范数是欧氏诱导范数。只看零初值时，因果逆 $G_v$ 的范数界为 $L=\nu^{-1/2}M(x_0)$。

证明沿用单移位稿的双符号能量比较。与 $z$ 配对并用 Young 不等式在外力上花去 $\nu\|\Lambda z\|^2$，再保留 $c\|\Lambda z\|^2$。由 $Q_+,Q_-$ 的最小频率平方分别为 $3,1$，以及[全频界](global.md) $\|T\|\le C$，余下增长项由下列矩阵的最大特征值正部 $b(t)$ 控制，
$$
\begin{pmatrix}-3\nu/4&2C\lambda(t)\\ 2C\lambda(t)&-\nu/4\end{pmatrix}.
$$
故
$$
 (\|z\|^2)' + c\|\Lambda z\|^2\le b(t)\|z\|^2+
 \Delta\nu^{-1}\|Qg\|_{\dot H^{-1/2}}^2,\qquad
 \frac12\int_s^t b(r)\,dr=\Gamma(x_s)-\Gamma(x_t).
$$
令 $E_Q^2=\|\Lambda^{1/2}Q h_s\|^2+\nu^{-1}\|Qg\|_{Y_s}^2$，$E_K$ 同理。乘积分因子并用 $b\ge0$，得
$$
\|z(t)\|^2+c\int_s^t\|\Lambda z(r)\|^2dr
 \le Z^2e^{-2\Gamma(x_t)},\qquad
 Z=\sqrt\Delta\, e^{\Gamma(x_s)}E_Q .
\tag{5}
$$
于是 $\|Qh\|_{X_s}\le Z/\sqrt\delta$。对壳上的热方程先用能量加 Young 得到初值与外力的平方和估计，再在直和空间用三角不等式，
$$
 \|Kh\|_{X_s}\le E_K+
 B\nu^{-1/2}\left(\int_s^\infty\lambda(t)^2\|z(t)\|^2dt\right)^{1/2}
 \le E_K+B Z\sqrt{I(x_s)}.
$$
第二步保留了 (5) 的终时因子并换元 $y=x_t$。振幅为零时直接取 $I(0)=0$。利用 $K,Q$ 的正交性即得 (4)。

当 $u\ge1$，$\sqrt{1/16+4u^2}-1/2\ge3u/2$，故 $\Gamma(y)\ge3(Cy-1)_+/8$。直接积分得
$$
 I(x)\le \min\{x^2/4,65/(36C^2)\}.
$$
这样即使 $x\to\infty$，壳强迫也只需常数倍的 $Z$。又 $\Gamma(x)=0$ 当 $Cx\le\sqrt3/8$，$\Gamma(x)=Cx/2-(\log x)/8+O(1)$ 当 $x\to\infty$，后式由被积式的大变量展开直接给出。故 (4) 在大振幅下给出 $M(x)=O(e^{Cx/2}x^{-1/8})$。与既有热估计可逐例择小。

## 3　反馈与收缩球

设 $x=A/\nu$，在 $s=0$ 的空间中，取任一已验证的全频对称双线性常数 $C_s$，
$$
 \|\mathcal B_s(f,g)\|_{\dot H^{-1/2}}\le C_s\|f\|_{\dot H^1}\|g\|_{\dot H^1}.
$$
若采用[对称极化作者稿 §4 (9)](https://github.com/awdawmip/enterprise-math/blob/aa265ec00181a448686c10b10fde15e9dae7bf0c/research_notes/ns-symmetric-polarization-20260910.md)的有限近场与解析尾证书，可取 $C_s=909/200$。这里按该输入原证据强度使用，未重做其近场认证。若更换常数，以下式子原样成立。

令 $\mathcal H(t)=\|f(t)\|_{\dot H^{1/2}}^2,\ \mathcal D(t)=\|f(t)\|_{\dot H^{3/2}}^2$。由 $\mathcal H(t)\le\|f\|_{X_0}^2-c\int_0^t\mathcal D$ 得 $\int_0^\infty\mathcal H\mathcal D\le \|f\|_{X_0}^4/(2c)$。对 $g$ 也这样做，空间插值和时间 Cauchy–Schwarz 给出
$$
 \|G_v\mathcal B_s(f,g)\|_{X_0}\le\alpha\|f\|_{X_0}\|g\|_{X_0},
 \qquad\alpha=\frac{C_s M(x)}{\nu\sqrt{3/2}} .
$$
对初始扰动 $h_0$，置 $\eta=M(x)\|h_0\|_{\dot H^{1/2}}$。若
$$
 \|h_0\|_{\dot H^{1/2}} <
 \frac{\nu\sqrt{3/2}}{4 C_s M(x)^2},
\tag{6}
$$
则 $w=U(\cdot,0)h_0-G_v\mathcal B_s(w,w)$ 在半径 $(1-\sqrt{1-4\alpha\eta})/(2\alpha)$ 的球内收缩。球内 Lipschitz 常数至多为半径乘 $2\alpha$，用的是 $\mathcal B_s(w,w)-\mathcal B_s(w',w')=\mathcal B_s(w-w',w+w')$。这得到完整方程在该邻域的解。对光滑初值可沿用原轨道的正则延拓判据，因 $\int\|w\|_{\dot H^1}^4$ 有限。式 (6) 给出的容许扰动量在大 $x$ 下为 $\Theta(\nu x^{1/4}e^{-Cx})$，适用对象为上述精确单壳背景。改进落在复合反馈和初始响应上，未宣称改进独立的空间常数 $C_s$。

## 4　逐时标量估计的下限

固定 (3) 的度量和黏性分配。若每一时刻都容许取下式在所有状态上的最小非负上界，
$$
 b_*(y)=\left[\sup_{\|z\|=1}\left(2y\langle z,S_0 z\rangle-\tfrac14\|\Lambda z\|^2\right)\right]_+ ,
$$
则用 $\nu b_*(x_t)$ 代替 $b(t)$ 得到的增长积分为
$$
 \Gamma_*(x)=\tfrac14\int_0^x b_*(y)\,dy/y.
$$
这里可只取有限支撑的 $Q$ 向量，因它们在 $\dot H^1$ 稠密，$S_0$ 有界。$b_*(y)\le 2y\|T\|$，在零点邻域内为零。反之 $S_0$ 只有两个互为伴随的异号块，故上谱端恰为 $\|T\|$。先取一个有限支撑单位向量使二次型离上谱端不足任意给定正数，再令 $y\to\infty$，黏性项除以 $y$ 后消失。由此 $b_*(y)/y\to2\|T\|$。积分平均得到
$$
 \lim_{x\to\infty}\frac{\Gamma_*(x)}x=\frac{\|T\|}2
 \ge\frac{\|T\|_{\rm ess}}2>1.16076 .
$$
固定其他有限的黏性花费常数时同一极限成立。故即使把逐时空间优化完全做完，这种积分因子仍付指数成本。要判断真正的解算子增长，还需控制不同时间可到达的方向，尤其是斜 Hermite 同号作用对交叉块方向的旋转。这里没有把任意逐时最坏状态拼成一条轨道。

## 5　复算范围

本目录运行

```sh
python3 -BI -S verify.py | cmp - results.json
```

标准库程序在 $\mathbf Q(i,\sqrt2,\sqrt3)$ 中从六个原参考系数逐格构造壳的 $12\times12$ Gram 矩阵，核对同输出交项、两块结构和六环相位。另核对 450 个交换子等式、有限低频分支、标量余项、27 组极值坐标变换以及四次多项式的有理根隔离与取值界。输出里标有 scaled 的两组端点需分别除以 $10^{16}$ 和 $10^{13}$，对应四次方程的正根及本质范数。高频极限、全时段传播、收缩和积分因子下限由解析证明给出。没有求解离散时间模型，没有把有限频率的检查外推为尾界，也没有作原生物理残差归因。下一步可把 $S_0$ 最坏方向的输运与黏性损失合并，对 $U(t,s)$ 本身建立上下界，区分逐时方法的障碍和实际放大。
