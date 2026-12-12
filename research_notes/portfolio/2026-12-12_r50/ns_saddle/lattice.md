# 将第二驻点响应放回原有序演化

证明[主文 (3)](README.md)。连续频率上的 $F,G,H,\chi,S,R,R_s,d_*$ 见[线性应变计算](strain.md)。本页 $C(k)$ 是该文 (15) 的双线性和，常数用 $c,C$ 时略去自变量。

## 1. 等比换元和格点归一化

在[式 (5)](flow.md)中改用 $z=n(y-y_\dagger)$，空间周期 $2\pi n$，频率格 $\mathcal K_n=n^{-1}\mathbb Z^3$，不要求 $n$ 为整数。用未除以 $n^3$ 的测度 $dz/(2\pi)^3$。对连续频率函数 $D(k)$，定义
$$
   D_{[n]}(z)=n^{-3}\sum_{k\in\mathcal K_n}D(k)e^{ik\cdot z},
 \qquad
  \|D_{[n]}\|_{\dot H^r_n}^2
        =n^{-3}\sum_{k\in\mathcal K_n,\ k\ne0}|k|^{2r}|D(k)|^2 .
$$
$L^2_n$ 加回零频的相应项。也对直接定义在格上的数据用同一记号。

原环面上取
$$
   f(t,y)=n\chi(s) F_{[n]}(z),\qquad
   g(t,y)=n\chi(s) G_{[n]}(z),\qquad s=s(t).
$$
两者光滑、零均值、无散、在 $t>0$ 时间紧支撑，且 $\|f\|_X+\|g\|_X\lesssim1$。确实 $nD_{[n]}(z)$ 在原环面上的 $\dot H^{1/2}$ 范数恰为 $\|D_{[n]}\|_{\dot H^{1/2}_n}$，$\dot H^{3/2}$ 范数多乘 $n$。在 $X$ 的耗散积分内
$$
          \nu n^2dt=\kappa_n(s)ds,\qquad
          \kappa_n(s)=\frac{n^2}{n^2-2s}.
$$
$\kappa_n$ 在 $0\le s\le S$ 时至多为 2，$F,G$ 的支撑固定且有界。

把真实输出写成 $G_v\mathcal B_s(f,g)(t,y)=(n/\nu)V(s,z)$。令
$b_n(z)=n b(y_\dagger+z/n)$，$\mathbb P_n$ 为放大环面的 Leray 投影。直接代入原方程得
$$
 \begin{aligned}
 \partial_s V+\mathbb P_n[(b_n\cdot\nabla)V+(\nabla b_n)V]
              -\kappa_n(s)\Delta V
     &=\kappa_n(s)\chi(s)^2\mathbb P_n
                         \mathcal C(F_{[n]},G_{[n]}),\qquad V(0)=0 .
 \end{aligned}                                                         \tag{22}
$$
导数均对 $z$。$\mathcal C$ 未投影且含两种次序。其格点数据正是[式 (15)](strain.md)的积分换成 $n^{-3}\sum_{l\in\mathcal K_n}$。在任意 $k$ 上与 $C(k)$ 相差 $O(n^{-1})$，因为被积函数在固定紧集支撑、对 $l$ 的一阶导数有统一界，可在每个边长 $1/n$ 的立方格上用均值定理。两者在 $k$ 上也有相同的固定紧支撑上界，故 $L_n^2$ 误差仍是 $O(n^{-1})$。

## 2. 逐个移位保留到共同输出再求余项

将 $\widetilde V(s,z)=H(s,\cdot)_{[n]}(z)$ 代入 (22)，记左边减右边为 $\mathcal E_s$。它是无散且零均值的场。我们证明
$$
                    \|\mathcal E_s\|_{L^2_n}
                        \lesssim n^{-1}R_s^{2+d_*},\qquad 0\le s\le S .
                                                                           \tag{23}
$$

设 $c_p=b_p e^{i p\cdot y_\dagger}$，$p$ 遍历六个有向参考标签。保留准确相位和同输出合并，有
$$
                 \sum_p c_p=0,\qquad
                 \sum_p i c_p p^T=M,\qquad p\cdot c_p=0 .
$$
前两式分别是驻点和应变条件。省略时间自变量，两个空间项在投影之前的格点数据为
$$
 \begin{aligned}
 n\sum_p i(c_p\cdot k)\,H(k-p/n)
    &=-(M^T k)\cdot\nabla_k H(k)+\mathcal R_1(k),\\
 \sum_p i c_p(p\cdot H(k-p/n))
    &=M H(k)+\mathcal R_2(k).
 \end{aligned}                                                           \tag{24}
$$
第一式的零阶项完整相消，其余按 Taylor 展开，第二式用一阶差估计。因此
$$
   |\mathcal R_1(k)|+|\mathcal R_2(k)|
   \lesssim n^{-1}\sup_{|l-k|\le 2/n}
                 (|k|\,|\nabla^2 H(l)|+|\nabla H(l)|).
$$
由[频率界 (21)](strain.md)，当右端可能非零时，$k_1\asymp R_s^{-1}$、$k_2\asymp R_s^{-\beta}$。这是因为 $R_s\le\sqrt n$，移位远小于两尺度。对非零被估项有 $|k|\asymp |l|,\ |l|^{-1}\lesssim R_s^\beta$。故点态误差
$$
                  \lesssim n^{-1}R_s^3 e^{-c k_3^2}.
$$
对给定的任一长度为一的 $k_3$ 段，前述两尺度区间中的格点数乘 $n^{-3}$ 至多 $O(R_s^{-1-\beta})$。可对每点取边长 $1/n$ 的不交立方格，整体落入沿三个正交方向各扩大 $O(1/n)$ 的长方体。无需特征方向与格轴对齐。由高斯衰减求和，投影不增范数，(24) 的总 $L^2_n$ 误差至多
$$
          C n^{-1} R_s^{3-(1+\beta)/2}=C n^{-1}R_s^{2+d_*}.
$$

(24) 的主项与[式 (18)](strain.md)一致，因为 $M$ 对称。余下的黏性误差有 $|\kappa_n(s)-1|\lesssim s/n^2$。由 (21) 同样求和，
$$
 \|\Delta\widetilde V\|_{L^2_n}\lesssim R_s^{1-(1+\beta)/2}=R_s^{d_*},
$$
其中 $|k|$ 的剩余一次幂可吸收进高斯衰减。右边外力的额外时间因子与其格点误差也满足 (23)。因此 (23) 已对全部模式成立。

## 3. 真解比较和末端频带

由[全局应变界 (6)](flow.md) 及 (23)，
$$
 \|V(S)-\widetilde V(S)\|_{L^2_n}
   \lesssim n^{-1}\int_0^S e^{2(S-s)} e^{(2+d_*)s}\,ds
   \lesssim n^{-1}R^{2+d_*}=R^{d_*}.                                    \tag{25}
$$
这里 $d_*>0$ 消去了时间长度损失。这个比较并未把真解投影到有限的试探频率集之外再弃去尾项。尽管试探解在每个固定尺度上频率有限，(25) 比较的是全部无散模式。

在[末端频带 (19)](strain.md) 内，取
$$
       a\le k_3<2a,\qquad a=2^j R^{-\beta},\quad
       j\ge0,\quad 2a\le1 .
$$
每个这样的长方体含至少 $c n^3 R^{-1-\beta}a$ 个格点。用同一个立方格覆盖，只需从每个面向内扣 $2/n$，因为最小边长至少是固定小常数乘 $R^{-1}\gg n^{-1}$。这些长方体个数 $\gtrsim\log R$，由 (20) 每个对 $\dot H_n^{1/2}$ 范数平方贡献至少 $c R^{1-\beta}$，于是
$$
 \|P_{\rm band}\widetilde V(S)\|_{\dot H_n^{1/2}}
                    \gtrsim R^{d_*}\sqrt{\log R}.
$$
这里 $P_{\rm band}$ 是所列格点的 Fourier 投影。整个带内 $|k|\le 3$，所以 (25) 在这个投影后的临界范数上只需再乘 $\sqrt3$。由 $\sqrt{\log R}\to\infty$，真解的临界范数仍有上述下界。注意在原环面上，这些频率长度都介于 $n R^{-\beta}$ 与 $3n$，下端也趋于无穷。

## 4. 实值对角反馈

恢复 $n/\nu$ 的原输出缩放。令 $T(f,g)=G_v\mathcal B_s(f,g)$。第 1 节的输入范数有界，输出的 $X$ 范数由 $t(S)$ 的这一项得
$$
                 \|T(f,g)\|_X\gtrsim
                 \nu^{-1}R^{d_*}\sqrt{\log R}.
$$
将复 $f,g$ 各拆成实部和虚部，所有实输入仍然具有一致的 $X$ 上界。由三角不等式至少有一组实输入对保持四分之一的下界。对这组输入用
$$
      4T(f,g)=T(f+g,f+g)-T(f-g,f-g)
$$
可取一个实值对角输入，范数仍有固定上界。因为 $R=\sqrt n=2^{1/8}x^{1/4}$，$d_*/4=(3-\sqrt{11/3})/16$，即得[主文 (3)](README.md)。
