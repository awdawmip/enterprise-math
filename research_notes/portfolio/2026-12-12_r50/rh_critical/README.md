# 临界截断下三因子与其他完整层的有符号联合能量

在 [12 月 12 日的临界配对问题](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/RS-RH-CRITICAL-JOINT-ENERGY-20261212.md)指定的固定窗内，**完整五因子层抵消了三因子层约 49.35% 的首阶振幅，联合能量余下约 25.66%**。若把所有更高奇数层也一起加入，余下的能量反而升至约 36.96%。普通素数组加全部偶数层提供另一个反向分量，可以把余量进一步压低。

这是母题 `OBJ-RH-COMPOSITE-ROAD-UNIFORM-ENERGY` 的知情前台作者证明，沿 `EM-DVR-3EFD0A` 保存，对应 `RS-RH-CRITICAL-JOINT-ENERGY-20261212`。问题、核、真实除数权、优化截断和三因子首项归属 [EM-DIRECT-E7559A 的第 22 轮报告及前驱](https://github.com/awdawmip/enterprise-math/tree/8f59cde644a26f1c36691b210151cba2984be9f6/research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a)。本文给出固定奇数层的下一项、真实全层奇偶分解和实际组间配对。不替代既有作者，不变更 Task、Result、Review 或工作真值。使用 P000 下 Heartbeat X6 固定轴的辅助标量观察，保留原整数与素数数据、原定义域及全部重数。连续积分和有限素因子变换只用于标量观察的估计。

## 1. 精确定义

令 $X=2^k,\ L=\log X,\ H=1+\log L,\ s=\log 2,\ Z=\zeta(2)=\pi^2/6$，并取

$$
 z=L/60,\quad W=\prod_{p\le z}p,\quad
 c_S=\gamma_E+\sum_p\frac{\log p}{p(p-1)},\quad
 \xi_*=-c_S-\frac{19}{24}+\frac74s,\qquad R=\lfloor e^{\xi_*}\sqrt X\rfloor .
$$

在整个 $x=Xt,\ 1/2\le t\le2$ 的窗口固定 $R,W$。所有组使用同一个核和真实系数

$$
 \Omega_x(n)=
 \begin{cases}
 2-2x/n,&x<n\le2x,\\
 4x/n-1,&2x<n<4x,\\
 0,&\text{其余},
 \end{cases}
 \quad
 h_y^{(d)}=\sum_{\substack{m\le y\\(m,d)=1}}\frac{\mu(m)^2}{\varphi(m)},\quad
 h_y=h_y^{(1)},\quad
 L_R(n)=\sum_{\substack{d\mid n\\d\le R}}\frac{\mu(d)d}{\varphi(d)}h_{R/d}^{(d)} .
$$

记 $\nu(n)$ 为含重数的素因子个数。普通素数组和各完整合数层为

$$
 P(x)=\sum_p(h_R-\log p)\Omega_x(p),\qquad
 A_j(x)=\sum_{\substack{(n,W)=1\\\nu(n)=j}}L_R(n)\Omega_x(n)\quad(j\ge2).
$$

写 $O=\sum_{j\ge3,\ j\ {\rm odd}} A_j$，$D=\sum_{j\ge2,\ j\ {\rm even}} A_j$，$F=P+D+O$。每个窗口实际只涉及有限个整数。外窗 $\chi(t)=\psi(t)-\psi(2t)$，其中 $\psi$ 在 $t\le1$ 为 1，在 $[1,2]$ 为 $2t^3-9t^2+12t-4$，在 $t\ge2$ 为零。用

$$
 \langle U,V\rangle_\chi^c=\int_{X/2}^{2X}\chi(x/X)\frac{U(x)V(x)}{x^2}dx,
 \qquad E_\chi(U)=\langle U,U\rangle_\chi .
$$

上标 $\mathbb Z$ 表示对闭区间内整数 $x$ 原位求和。下文无上标的配对同时适用两种定义。

令 $M_i=\int\chi(t)(\log t)^i\,dt$，$h(t)=\log t-M_1/M_0$。前驱给出 $M_0=3/4,\ M_1/M_0=s-7/12$ 以及

$$
 V_\chi=\int\chi h^2=2s-\tfrac32s^2-\tfrac{119}{192}>0,\qquad
 M_*=Z^2s^2 V_\chi .
$$

## 2. 实际算术和的共同方向

对任意观察 $U$，记 $u_U(t)=L U(Xt)/(Xt)$。由[固定奇数层定理 (1)](fixed_odd.md)，对每个固定奇数 $j\ge3$，

$$
 u_{A_j}(t)=-s\,d_j h(t)+O_j(H^{j-1}/L),
 \qquad d_j=(-1)^{(j-1)/2}\frac{\pi^{j-1}}{j!}.
\tag{1}
$$

事实上，取 $f(u)=\Omega_t(u)$，换元 $u=tv$。$\int\Omega_1=2s,\ \int\Omega_1\log v=5s^2-2s$ 使 $t^{-1}\int f(u)(c_S+\xi_*-\tfrac12\log u)du=-s h(t)$。所以 $u_{A_3}=Zs h+O(H^2/L)$，$u_{A_5}=-(\pi^4/120)s h+O(H^4/L)$。推导先处理小素因子面、真实互素修正、重复幂与截断壳，最后才使用生成函数求系数。

[全部奇偶层的直接分解 (1)、(6)](parity.md) 另给

$$
 u_O=s h+O(1/L),\qquad
 u_{P+D}=-s h+O(1/L).
\tag{2}
$$

此处用完全积性符号 $(-1)^{\nu(n)}$ 对原算术和直接投影，再扣除奇数层内的 $h_R$ 普通素数源。无须假设随 $j$ 增长的误差可求和。等式 (1)、(2) 对整个闭窗一致。

## 3. 混合项、正交余量和遗漏层

对下表每一行，定义 $b$ 使 $u_B=b Zs h+O(\epsilon)$。取 $\epsilon=H^4/L$ 用于 $A_5$，$\epsilon=H^2/L$ 用于第二、三行。最后一行 $J\ge3$ 为预先固定的奇数，取 $\epsilon=H^{J-1}/L$。令 $S_J=\sum_{5\le j\le J,\ j\ {\rm odd}} A_j$，$T_J=\sum_{j>J,\ j\ {\rm odd}} A_j$。

| 由算术成员资格定义的 $B$ | $b$ | 留在 $F-A_3-B$ 的部分 |
|---|---:|---|
| $A_5$ | $-\pi^2/20$ | $P+D+T_5$ |
| 全部奇数层 $j\ge5$ | $1/Z-1$ | $P+D$ |
| $P+D$ | $-1/Z$ | $T_3$ |
| $P+D+S_J$ | $(-1-\sum_{5\le j\le J,\ j\ {\rm odd}} d_j)/Z$ | $T_J$ |

具体地，在 $L^2(\chi(t)dt)$ 中，$u_B$ 投影到 $h$ 上的系数为 $bZs+O(\epsilon)$，正交余量的范数为 $O(\epsilon)$。因为一致误差的范数至多是其上界乘 $\sqrt{M_0}$，该估计同时控制了正交部分。由 (1)、(2) 逐项相乘，

$$
 \boxed{\frac{2L^2}X\langle A_3,B\rangle_\chi=2b M_*+O(\epsilon),
 \qquad
 \frac{L^2}X E_\chi(A_3+B)=(1+b)^2 M_*+O(\epsilon).}
\tag{3}
$$

下表用 [32 位向外有理区间](certificate.json) 的近似值表示极限。

| $B$ | 双向混合系数 | 联合能量系数 | 联合能量相对于 $M_*$ |
|---|---:|---:|---:|
| $A_5$ | $-0.058793975$ | $0.015283608$ | $0.256562287$ |
| 全部奇数层 $j\ge5$ | $-0.046712154$ | $0.022015882$ | $0.369575361$ |
| $P+D$ | $-0.072429348$ | $0.009157285$ | $0.153721157$ |
| $P+D+A_5$ | $-0.131223323$ | $0.000612593$ | $0.010283445$ |
| $P+D+A_5+A_7$ | $-0.117407293$ | $0.000012621$ | $0.000211874$ |

对每个固定的奇数 $J\ge3$，最后一类的极限**严格为正**。由 $\sin\pi=0$ 和 $d_1=1$，其 $Z(1+b)=\sum_{j>J,\ j\ {\rm odd}}d_j$。对 $j\ge3$，$|d_{j+2}/d_j|=\pi^2/((j+1)(j+2))<1$。因此

$$
 0< |d_{J+2}|-|d_{J+4}|\le Z|1+b|\le |d_{J+2}|.
$$

这是固定 $J$ 后令 $X$ 趋于无穷的实际结果。保留更多层会压低极限系数，不能据此选取无界 $J(X)$。

**恢复普通素数和偶数层的常数项。** 单独的普通素数和偶数层在 $U(Xt)/(Xt)$ 中分别含 $-s,+s$。按 [奇偶分解 (6)–(7)](parity.md) 保留到第二阶后，可得
$$
 \frac{2L^2}X\langle P,O\rangle_\chi
 =2s^2 M_0(1-23s^2/12)+O(1/L)
 =0.05702861245\ldots+O(1/L).
$$
相应的 $D,O$ 混合系数为 $-2s^2(V_\chi+M_0(1-23s^2/12))$。两项合起来才得到 $-2s^2 V_\chi$。式 (3) 对 $P+D$ 的使用是对完整算术和的求值，没有丢掉两者的范数或混合项。这里的 $P,O$ 结论不能单独指定 $P,A_3$ 的 $X/L^2$ 系数。

## 4. 闭整数费用与结论范围

对真实源 $U(x)=\sum_n a_n\Omega_x(n)$ 记 $N_U=\sum_{X/2<n<8X}|a_n|$。固定奇数层由[固定层证明](fixed_odd.md)有 $N_{A_j}\ll_j X/L$。$N_P\ll X$ 来自普通素数定理。任意合数层的并可用 $\sum_{n\le8X}|L_R(n)|\le8X\sum_{d\le R}|\lambda_d|/d\ll XL^2$，见[奇偶分解 (3)](parity.md)。这些都是当前 $R,W$ 的界。

[前驱的 Bernoulli 转移 (1.5)](https://github.com/awdawmip/enterprise-math/blob/97615c4bf1bcb59e2fd971c5eac726e1f0537b0c/research_notes/portable_direct/rh_true_blocks_integer_energy_dickman_second_order_20261205_e7559a/sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md) 给出单次配对的绝对误差至多为 $73N_U N_V/(4X^3)$。因此 $A_3,A_5$ 及其联合能量费用为 $O(1/(XL^2))$，$A_3$ 与含无限层的组配对至多为 $O(L/X)$，一般组间和联合能量至多为 $O(L^4/X)$。双向混合项的界乘二。闭整数端点的外窗权准确为零。上述误差乘以 $L^2/X$ 后全被 (3) 的余项吸收。

原观察 $G(x)=\sum_{n\ge1}\Omega_x(n)-\sum_p\log p\,\Omega_x(p)$ 保留全部整数背景。与 $G$ 的另行比较只适用于完整 $F$，费用见[奇偶分解第 4 节](parity.md)。这里的相消都没有给出无界有符号非对角项的次多项式估计、负节点计数的固定幂节省或 RH 结论。父题的有理频率锚定相关也不在本计算中。

## 5. 复算与下一步

[verify.py](verify.py) 只用 Python 标准库，在本目录运行

```sh
python3 -B verify.py > rebuilt.json
cmp rebuilt.json certificate.json
```

若本机 Git 数据含完整历史，用 `python3 -B verify.py --verify-sources > rebuilt.json` 可附加核对 [16 份冻结输入](sources.json)的 SHA-256。主报告摘要为 `577b5c68cd30a06b6b3a92ddd30f010aade466358e6c88d5c9dc5e37e373b068`。普通素数定理和常数恒等式沿用其中的 `SOURCE_NOTES.md`。程序以 $2\operatorname{atanh}(1/3)$ 和 $3\sum_{k\ge1}(k^2\binom{2k}{k})^{-1}$ 分别计算 $s,Z$，尾项以首个未用项乘 $9/8,4/3$ 上界。窗口的六个对数矩由分段原函数在 $\mathbb Q[s]$ 内核对。

另用 $X=4096,R=29,W=6$ 做有限代数核对，包含 359 个重复因子源、141 个被 $R$ 整除的源、15 个五因子源，原核直接按重数分层与两种除数重排完全相等。该样例只检验恒等式，不模拟临界参数的极限。输出 `certificate.json` 的 SHA-256 为 `241e212b610f7f71c980c3b1716f0ce181807926267e7fe08e53153ab61d7342`。

仍需分辨 $P,A_3$ 自身在 $X/L^2$ 上的配对。下一步需让截断壳层保留符号，并把 $p^2q$ 的实际源计到第二阶。
