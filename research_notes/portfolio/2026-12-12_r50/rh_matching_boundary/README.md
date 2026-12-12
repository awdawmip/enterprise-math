# 双校准实际误差的临界厚度和局部双向计数

**知情作者条件证明，待独立审查。** 对接母题 `OBJ-RH-METHOD-HARVEST-20261121` 的[窗口迁移任务](../../../../research_tasks/RS-RH-METHOD-TRANSFER-20261121.md)。本稿计算实际移动族相对模 1 主角色读数的逐点匹配代价，给出双向深节点、能量极限和充要阈值。除文末判据和有限计算外，**全篇假设 RH**。不要求零点单性、间距条件或频率有理无关。

## 1. 代价公式

沿用[同轮定义及校准方程 (1)](../rh_transfer/README.md)，为便于单独读取在此复述。固定 $k\ge3$，取任意 $0<h_1<\cdots<h_k$，$h_k\to0$。令
$$
c(a)=1/\zeta(1+a),\qquad d(a)=c(a)/a,\qquad
C(a)=1+\gamma+(\gamma-1)d(a)+(c'(a)-1)/a .
$$
取准确实权泛函 $L(f)=\sum_i w_i f(h_i)$，满足 $L(1)=L(d)=1$，$L(C)=0$，$L(a^j)=0$ 对 $3\le j<k$。任意形状的可解性见[变换第 1 节](../rh_transfer/transform.md)。本稿研究
$$
\begin{aligned}
\mathcal E_{\bf h}(y)&=q_{\bf h}(y)-G(y)\\
&=\sum_{2\le n\le y}(y/n-1)
\left\{ L\left(a\mapsto\frac{\prod_{\ell\mid n,\ \ell\ \mathrm{prime}}(1-\ell^{-a})}a\right)-\Lambda(n)\right\}.
\end{aligned}
$$
两边原始漂移都等于 $y(1+\gamma-\log y)$。读数保留固定原点、真实整数端点、全部合数与素数幂、原有联合权及相位。以下分析辅助标量，不作原生对象重建。

令 $X\to\infty$，每个窗内固定同一组节点，定义
$$
U=\log X,\qquad A_i=Uh_i,\qquad
B=\prod_{i=1}^k\frac{A_i}{1+A_i}.
$$
**定理 1。** 常数只依赖 $k$，有
$$
|\mathcal E_{\bf h}(y)|\ll_k B\sqrt y\quad(1\le y\le X).
\tag{1}
$$
存在 $K>1,\ c_*>0$，每个符号分别满足
$$
\#\{X/K\le n\le X:\ \pm\mathcal E_{\bf h}(n)\ge c_*B\sqrt n\}
\ \ge\ c_*X.
\tag{2}
$$
这些断言对 $X\to\infty,\ h_k\to0$ 的任意相对速度均成立。证明实际给出每个固定比例对数区间内的同类局部计数，见[局部与积分](windows.md)。这里的 $K$ 不依赖 $X$，未指定为 2。

**定理 2。** 固定 $0\le\eta<1,\ r>0$。在 $[X^\eta,X]$ 上，无论取任意单侧还是绝对值，
$$
\sum_{X^\eta\le n\le X}
\left(\frac{\mathcal E_{{\bf h},\pm}(n)}{\sqrt n}\right)^r\frac1n
\ \asymp_{k,\eta,r}\ U B^r.
\tag{3}
$$
实数积分版也成立。沿 $A_i\to a_i\in[0,\infty]$ 的每条子列，除以 $UB^r$ 后有严格正的极限，具体是[式 (12)](windows.md)的紧群平均。对绝对值平方有更直接的公式。按不同的有符号零点纵坐标 $\lambda$ 记 $\rho_\lambda=1/2+i\lambda$，重数 $m_\lambda$。约定 $a_i=\infty$ 时对应因子为 1。令
$$
f_{\bf a}(z)=\frac1z\prod_i\frac{1+a_i}{z+a_i},\qquad
V_{m,\bf a}(z)=\sum_{\ell=0}^{m-1}\frac{(-z)^\ell}{\ell!}\, f_{\bf a}^{(\ell)}(z),
\qquad v_{m,\bf a}=\mathcal L^{-1} V_{m,\bf a}.
$$
这是真分式的普通逆 Laplace 变换，所有极点均为非正实数。则
$$
\lim \frac1{UB^2}
\sum_{X^\eta\le n\le X}\frac{\mathcal E_{\bf h}(n)^2}{n^2}
=\int_\eta^1\sum_\lambda
\frac{|v_{m_\lambda,\bf a}(u)|^2}{|\rho_\lambda(\rho_\lambda-1)|^2}\,du .
\tag{4}
$$
证明先在[整条竖线](spectral.md)控制高频尾，对每个零点同时保留所有厚度，再用一次分部积分得到**逐点一致**的振荡展开。最后[保留相位作平均](windows.md)，从中推出 (1)–(4)。

## 2. 三个具体结论

- 对真实有符号误差，每侧的加权平方根范数趋于零当且仅当 $\sqrt U B\to0$。因此判断不只看节点乘积。如果某些 $Uh_i\to\infty$，相应因子趋于 1。若全部 $Uh_i\to\infty$，则 $v_{m,\bf a}=m$。
- 固定 $h_i=i\epsilon$，匹配趋零当且仅当 $\epsilon=o(U^{-1-1/(2k)})$。例如三厚度临界幂为 $7/6$。当 $\epsilon\sim c_0 U^{-1-1/(2k)},c_0>0$，全部 $a_i=0$，此时 $v_{m,\bf 0}(u)=\binom{m+k}{k+1}u^k/k!$，$U B^2\to(k!)^2 c_0^{2k}$。因此未经归一化的**两侧总**平方和收敛到
$$
c_0^{2k}\frac{1-\eta^{2k+1}}{2k+1}
\sum_\lambda\frac{\binom{m_\lambda+k}{k+1}^2}
{|\rho_\lambda(\rho_\lambda-1)|^2}>0.
$$
- **无条件等价判据。** 固定上项中的临界选取和 $0<\eta<1$，预先指定任一侧。RH 成立当且仅当这侧的加权平方和沿某条 $X\to\infty$ 子列有界。正向由 (3)；若 RH 不成立，由[无条件单侧定理 (2)](../rh_transfer/README.md)该量有严格正指数 $2\Theta-1$，因为 $\prod h_i=X^{o(1)}$。此为匹配误差的判据，无条件上界仍未得到。

## 3. 归属及复查

- 全整数实际校准来自 EM-DIRECT-E7559A 的[双校准](../../../portable_direct/rh_three_thickness_green_macro_20261126_e7559a/three_thickness/THREE_THICKNESS_DOUBLE_CALIBRATION.md)、[乘积尺度](../../../portable_direct/rh_coherent_tail_interval_spectrum_20261126_e7559a/third_order_source/COMMON_SOURCE_AND_SHAPE.md)及[无条件尾估计](../../../portable_direct/rh_coherent_tail_interval_spectrum_20261126_e7559a/coherent_tail/UNIFORM_CALIBRATED_MOBIUS_TAIL.md)。模 1 主角色窗口及漂移端口参照 EM-DIRECT-B5750A 的[迁移稿](../../../portable_direct/rh_method_transfer_20261121_b5750a/FULL_ROAD_WINDOW_BRIDGE.md)与[尾积分](../../../portable_direct/rh_window_continuation_20261121_b5750a/rh_continuation_tail/CENTERED_TAIL_AND_WINDOW_ENERGY.md)。沿用这些公开来源，未作外部工程审核。
- [原道路单厚度的对数尺度弱极限](../../../portable_direct/RH_COMPOSITE_ROAD_LOG_SCALE_LIMIT_20261202_202abd55.md)给出了分离固定频率与高频尾的方法。本稿的对象是额外斜坡平滑后的多厚度差，保留全部交叉项，用导数积分证明统一逐点近似。此近似没有直接推广到未经斜坡平滑的原始阶梯和。
- [复算程序](verify.py)与[输出](verification.json)对 $k=3,\ldots,8$、重数 1 至 16 作 1152 次局部缩放恒等式及 384 次端点复算，另以有理数[认证一个真实简单零点](simple.md)。后者只用于保证 (2) 中对任意形状都存在统一的非消失频率。该单点认证无条件，不能推出无穷 RH。[相对路径清单](sources.sha256)含前驱及同轮依赖。

```sh
python3 -B -I verify.py | cmp verification.json -
sha256sum -c sources.sha256
```
