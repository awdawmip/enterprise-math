# 稀疏锚点观察返回完整匹配道路的显式支付

2026-11-29；EM-DIRECT-E7559A / TASK_RESEARCH。P000 / Heartbeat X6 固定原生轴辅助标量观察；本稿使用完整整数源、真实端点和原闭窗口权重。

## 1. 输入和观察

保持完整道路

\[
q_D(y)=y(1+\gamma-\log y)+\sum_{n\le y}(y/n-1)D_n,
\qquad q^*=q_\Lambda,
\]

以及真实全前缀误差

\[
|D_n-\Lambda(n)|\le a_m(\log n)^k,\qquad
\eta_B=a_m(\log B)^k,\qquad k\ge c\log B,
\quad0<c\le1.
\]

此前完整匹配核定理给出每个整数 `2≤y≤B` 的逐点结论

\[
|q_D(y)-q^*(y)|\le\frac{\eta_B}{c(c+1)}y=:e_B y.
\tag{1}
\]

它来自原前史求和，没有在窗口左端重置道路。

取 `X≥2,2X≤B`，任意整数网格 `Π={X=x_0<…<x_M=2X}`，节点帽为 `φ_i`。定义

\[
\mu_i=\sum_{n=X}^{2X}\frac{\phi_i(n)}{n^2},\qquad
\mathcal A_\Pi(q)=\left(\sum_i\mu_i q(x_i)_+^2\right)^{1/2}.
\]

## 2. 完整误差进入稀疏锚点预算

正部是 1-Lipschitz；加权欧氏范数的反三角不等式和 (1) 给

\[
|\mathcal A_\Pi(q_D)-\mathcal A_\Pi(q^*)|
\le e_B\left(\sum_i\mu_i x_i^2\right)^{1/2}.
\tag{2}
\]

在相邻节点 `[a,b]`、`h=b-a` 内，线性插值准确满足

\[
\frac{b-n}{h}a^2+\frac{n-a}{h}b^2
=n^2+(n-a)(b-n).
\]

因此闭窗口的准确权重为

\[
\boxed{\sum_i\mu_i x_i^2
=X+1+\sum_{[a,b]\in\Pi}\sum_{t=1}^{h-1}
\frac{t(h-t)}{(a+t)^2}.}
\tag{3}
\]

端点各计一次。对于均匀间距 `r|X`，由
`Σ_{t=1}^{r-1}t(r-t)=r(r²−1)/6` 得

\[
\boxed{|\mathcal A_\Pi(q_D)-\mathcal A_\Pi(q^*)|
\le\frac{\eta_B}{c(c+1)}
\sqrt{X+1+\frac{r^2-1}{6X}}.}
\tag{4}
\]

这笔支付在 `η_B√B→0` 时，对 `2X≤B` 的全部均匀网格一致趋零。

## 3. 直接返回实际正能量

本轮稀疏锚点定理已给

\[
\|q^*_+\|_{w,[X,2X]}
\le\mathcal A_\Pi(q^*)+\rho_\Pi,
\quad
\rho_\Pi^2=\sum_{[a,b]}\sum_{t=1}^{h-1}
\frac{t^2(h-t)^2}{4a^2(a+t)^2}.
\]

(1) 同时给真实完整道路的有限闭块误差

\[
\|q_D-q^*\|_{w,[X,2X]}\le e_B\sqrt{X+1}.
\]

合并得

\[
\boxed{
\|(q_D)_+\|_{w,[X,2X]}
\le\mathcal A_\Pi(q_D)+\rho_\Pi
+\frac{\eta_B}{c(c+1)}
\left[\sqrt{X+1}+
\sqrt{X+1+\frac{r^2-1}{6X}}\right]
}
\tag{5}
\]

其中 (5) 的简写使用均匀网格。非均匀情形将第二平方根换成 (3) 的准确量。

对于此前已构造的有理厚度族 `m=ceil(0.7 log B)`、`θ=1/2`，完整匹配结果已有 `η_B√B→0`，所以 (4)、(5) 的新增费用均一致消失。实际锚点获取成本仍须计算；该传递没有给实际锚点的无界次多项式估计。

## 4. 使用真实锚点时，更直接的局部支付

若只要求实际道路的上界，本轮稀疏锚点分支还证明了更直接的结论。由 `D_m≥−η_{2X}`，在每个真实采样间隙 `[a,b]`，准确 Green 分解给

\[
q_D(n)-I_\Pi q_D(n)
\le J_g(n)-g(n)+\eta_{2X}\sum_{a<m<b}G_{[a,b]}(n,m)/m
\le(1+\eta_{2X})\frac{(n-a)(b-n)}{2a}.
\]

因此

\[
\boxed{\|(q_D)_+\|_{w,[X,2X]}
\le\mathcal A_\Pi(q_D)+(1+\eta_{2X})\rho_\Pi.}
\tag{6}
\]

式 (6) 的完整前史已包含在实际锚点里；式 (4) 则负责将实际锚点与参考道路锚点比较。两条公式承担不同用途，不能把局部曲率支付误当成取得真实锚点的费用。

## 5. 本稿的验证范围

这是在此前完整道路误差定理和本轮稀疏观察定理上的解析接合。新增有限求和恒等式 (3) 在 `verify_transfer_weights.py` 中用精确有理数核对，并直接检查端点和不均匀网格。数值核验检查实现和约定，解析证明负责任意网格与无界量词。
